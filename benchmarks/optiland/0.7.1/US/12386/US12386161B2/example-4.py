"""US12386161B2/example-4: telephoto lens, 16 elements, 198 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 198 / 2.05
HALF_FIELD = 6.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (174.54, 5.0, (1.59349, 67)),  # 1
    (289.447, 0.2, None),
    (98.775, 13.84, (1.43387, 95.1)),
    (1295.204, 0.2, None),
    (84.449, 9.87, (1.497, 81.5)),  # 5
    (232.436, 0.2, None),
    (73.986, 17.37, (1.497, 81.5)),
    (-295.998, 2.0, (1.8707, 40.7)),
    (69.37, 4.61, None),
    (70.644, 6.3, (1.497, 81.5)),  # 10
    (177.413, 4.82, None),
    (478.926, 4.01, (1.94594, 18)),
    (-478.755, 0.2, None),
    (148.546, 3.0, (1.804, 46.5)),
    (46.627, 24.36, None),  # 15
    (INF, 4.56, None),  # 16: stop
    (-79.969, 1.4, (1.7725, 49.6)),
    (800.0, 6.02, (1.51742, 52.4)),
    (-53.956, 14.09, None),
    (41.447, 4.25, (1.834, 37.2)),  # 20
    (225.784, 1.4, (1.84666, 23.8)),
    (51.524, 3.72, None),
    (-230.448, 4.98, (1.7645, 49.1)),
    (-69.264, 1.0, None),
    (-106.542, 1.49, (1.84666, 23.8)),  # 25
    (-80.086, 1.2, (1.497, 81.5)),
    (39.19, 7.26, None),
    (55.08, 3.12, (1.58313, 59.4)),
    (88.761, 38.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    23: (0.0, -9.23397e-06, -6.40417e-09, -9.52243e-12),
    24: (0.0, -7.11589e-06, -4.70098e-09, -6.63629e-12),
    29: (0.0, -6.7498e-07, -3.4542e-10, -7.82351e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386161B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
