from enum import Enum
from src.routing_algorithms.geo_routing import GeoRouting
from src.routing_algorithms.q_learning_routing import QMAR
from src.routing_algorithms.random_routing import RandomRouting
from src.routing_algorithms.ai_routing import AIRouting
from src.routing_algorithms.qgeo_routing import QGeoRouting

class RoutingAlgorithm(Enum):
    QGEO = QGeoRouting
    RND = RandomRouting
    Q_Proposed = QMAR
    AI = AIRouting
    GEO = GeoRouting


    @staticmethod
    def keylist():
        return list(map(lambda c: c.name, RoutingAlgorithm))
