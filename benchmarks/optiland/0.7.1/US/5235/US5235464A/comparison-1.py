"""US5235464A/comparison-1: flat plate that focuses by its radial gradient index. Optiland 0.7.1.

Optiland's paraxial functions do not follow the gradient, so the focal length comes from a real ray
close to the axis. It starts in front of the plate.
"""

import json

import numpy as np
from optiland.materials import GradientMaterial
from optiland.optic import Optic
from optiland.rays import RealRays

INF = np.inf
D = 0.5875618
HEIGHT = 0.01

GRADIENT = GradientMaterial(n0=1.72151, nr2=-2.6321e-03, nr4=1.9674e-06)
ROWS = [  # radius, thickness, material
    (INF, 0.0, "air"),  # stop
    (INF, 10.0, GRADIENT),
    (INF, 17.0193, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US5235464A/comparison-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 1
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 10.0)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)

one = np.ones(1)
rays = RealRays(0 * one, HEIGHT * one, -5 * one, 0 * one, 0 * one, one, one, D * one)
lens.surfaces.trace(rays)
print(json.dumps({"f": -HEIGHT * value(rays.N) / value(rays.M)}))
