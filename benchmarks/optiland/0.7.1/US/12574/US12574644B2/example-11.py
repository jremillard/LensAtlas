"""US12574644B2/example-11: zoom lens, 14 elements, 20.61 to 67.89 mm, f/4.12 to 4.14. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d19, d21, d25, d27
    1: (20.61, 4.12, 43.84, 0.8, 20.05, 3.69, 2.29, 12.01, 15.51),
    2: (35.77, 4.13, 31.14, 11.55, 10.07, 1.8, 2.0, 14.19, 27.03),
    3: (67.89, 4.14, 17.665, 33.18, 2.0, 1.2, 4.57, 12.23, 41.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.33601e-06, -9.43638e-08, 3.19056e-10, 3.5181e-13),
    7: (0.0, -2.37393e-06, -1.12512e-07, 3.66476e-10, 0.0),
    13: (0.0, -1.54686e-07, 2.4631e-08, 4.39748e-11, 0.0),
    14: (0.0, -2.16974e-06, 1.82551e-08, 2.59121e-11, -6.99778e-13),
    20: (0.0, -2.89996e-05, -1.98848e-09, -8.38739e-11, 0.0),
    21: (0.0, 3.89148e-05, -3.56449e-08, 1.48904e-10, 0.0),
    24: (0.0, 3.04171e-05, -1.22718e-07, 4.44147e-10, -6.10321e-13),
    25: (0.0, 3.04735e-05, -4.96099e-08, 1.76974e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d19, d21, d25, d27):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (81.992, 1.7, (1.86966, 20)),  # 1
        (59.539, 6.93, (1.72916, 54.7)),
        (606.557, d3, None),
        (102.401, 1.3, (1.7725, 49.6)),
        (14.527, 7.7, None),  # 5
        (-45.354, 1.0, (1.76802, 49.2)),
        (63.357, 0.2, None),
        (39.522, 4.17, (1.7651, 25.9)),
        (-46.114, 1.87, None),
        (-21.316, 1.0, (1.497, 81.6)),  # 10
        (-62.555, d11, None),
        (INF, 1.5, None),  # 12: stop
        (21.371, 6.7, (1.58151, 64.6)),
        (-97.562, 2.8, None),
        (41.556, 6.8, (1.497, 81.6)),  # 15
        (-15.675, 1.0, (1.95375, 32.3)),
        (-221.343, 1.81, None),
        (-27.907, 1.46, (1.497, 81.6)),
        (-43.623, d19, None),
        (26.707, 6.18, (1.4971, 81.6)),  # 20
        (-19.704, d21, None),
        (242.535, 2.38, (1.84666, 23.8)),
        (-55.745, 0.2, None),
        (-44.317, 1.0, (1.76802, 49.2)),
        (36.495, d25, None),  # 25
        (-21.191, 1.0, (1.497, 81.6)),
        (-33.0, d27, None),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12574644B2/example-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
