"""US5764399A/table-2: f-theta lens with toroidal surfaces for a laser printer. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTHS = (0.77, 0.78, 0.79)
HALF_FIELD = 27.8


def glass(*indices):
    return DataMaterial.from_samples(list(WAVELENGTHS), list(indices))


S_BSL7 = glass(1.510934, 1.5107229, 1.5105174)
S_TIM22 = glass(1.6359261, 1.6355023, 1.635093)
S_LAL14 = glass(1.6885263, 1.6882085, 1.6878997)
S_PHM52 = glass(1.611621, 1.6113792, 1.6111447)
S_TIH53 = glass(1.8255457, 1.8248082, 1.8240979)

ROWS = [  # radius in YZ, radius in XZ, thickness, material
    (INF, 43.41, 4.0, S_BSL7),
    (INF, INF, 84.91, "air"),
    (INF, INF, 86.092, "air"),  # stop: the polygon mirror
    (-492.986, -492.986, 12.0, S_TIM22),
    (INF, 93.437, 11.655, "air"),
    (931.218, 931.218, 31.146, S_LAL14),
    (-211.607, -49.255, 27.789, "air"),
    (-798.65, -798.65, 31.318, S_PHM52),
    (-175.702, -175.702, 10.0, "air"),
    (-163.479, -163.479, 10.0, S_TIH53),
    (-336.553, -336.553, 282.372, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US5764399A/table-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (ry, rx, thickness, material) in enumerate(ROWS, start=1):
    extra = {"radius": ry}
    if rx != ry:
        extra = {"surface_type": "toroidal", "radius": ry, "radius_y": ry, "radius_x": rx}
    lens.surfaces.add(index=i, thickness=thickness, material=material, is_stop=i == 3, **extra)
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 5.0)
lens.fields.set_type("angle")
for angle in (0, 13.9, HALF_FIELD):
    lens.fields.add(y=angle)
for w in WAVELENGTHS:
    lens.wavelengths.add(w, is_primary=w == 0.78)

print(json.dumps({"f": value(lens.paraxial.f2())}))
