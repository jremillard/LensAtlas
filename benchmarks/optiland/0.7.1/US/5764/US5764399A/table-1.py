"""US5764399A/table-1: f-theta lens with toroidal surfaces for a laser printer. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTHS = (0.77, 0.78, 0.79)
F_THETA = 300.0  # printed focal length
HALF_FIELD = 30.6


def glass(*indices):
    return DataMaterial.from_samples(list(WAVELENGTHS), list(indices))


S_BSL7 = glass(1.510934, 1.5107229, 1.5105174)
S_TIM2 = glass(1.6094527, 1.6090681, 1.6086962)
S_BSM16 = glass(1.6136332, 1.6133735, 1.6131211)
S_LAL18 = glass(1.7203985, 1.7200636, 1.7197382)
S_TIH14 = glass(1.7446238, 1.7440176, 1.7434333)

ROWS = [  # radius in YZ, radius in XZ, thickness, material
    (INF, 43.41, 4.0, S_BSL7),
    (INF, INF, 84.91, "air"),
    (INF, INF, 95.0, "air"),  # stop: the polygon mirror
    (-578.37, -578.37, 15.335, S_TIM2),
    (INF, 71.395, 4.0, "air"),
    (1217.997, 1217.997, 30.0, S_BSM16),
    (-173.805, -173.805, 1.79, "air"),
    (INF, INF, 20.175, S_LAL18),
    (-269.029, -51.338, 8.67, "air"),
    (-212.56, -212.56, 10.0, S_TIH14),
    (-758.178, -758.178, 275.419, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US5764399A/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (ry, rx, thickness, material) in enumerate(ROWS, start=1):
    extra = {"radius": ry}
    if rx != ry:
        extra = {"surface_type": "toroidal", "radius": ry, "radius_y": ry, "radius_x": rx}
    lens.surfaces.add(index=i, thickness=thickness, material=material, is_stop=i == 3, **extra)
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 5.0)
lens.fields.set_type("angle")
for angle in (0, 15.3, HALF_FIELD):
    lens.fields.add(y=angle)
for w in WAVELENGTHS:
    lens.wavelengths.add(w, is_primary=w == 0.78)
lens.ray_tracer.set_aiming("robust")

focal = value(lens.paraxial.f2())


def height(angle, wavelength=0.78):
    return abs(value(lens.trace_generic(0, angle / HALF_FIELD, 0, 0, wavelength).y))


out = {
    "f": focal,
    "lateral_0p77": height(HALF_FIELD, 0.77) - height(HALF_FIELD),
    "lateral_0p79": height(HALF_FIELD, 0.79) - height(HALF_FIELD),
    "linearity_10": height(10.0) - F_THETA * math.radians(10.0),
    "linearity_24p5": height(24.5) - F_THETA * math.radians(24.5),
}
print(json.dumps(out))
