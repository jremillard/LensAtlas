"""US11143852B2/embodiment-6: zoom lens, 16 elements, 24.7 to 68 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d24, d30
    1: (24.7, 2.9028, 42.2046, 1.0, 30.441, 3.6953, 6.9276, 10.5001),
    2: (49.9999, 2.9012, None, 17.523, 6.1788, 1.8047, 8.8182, 25.4989),
    3: (68.0, 2.8996, None, 33.0236, 1.3, 1.0, 9.623, 29.2137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.24988e-06, -1.66142e-09, -2.63883e-12, 4.74801e-15, -2.52742e-18),
    11: (0.0, 8.09226e-06, -2.11044e-08, 1.56833e-10, -3.14472e-13, 0.0),
    12: (0.0, -3.66948e-08, -3.27265e-08, 1.51394e-10, -3.94734e-13, 0.0),
    14: (0.0, -8.83574e-06, -3.75055e-09, -6.865e-11, -7.24861e-14, 3.21734e-16),
    15: (0.0, -9.08618e-07, 7.26658e-09, -6.35024e-11, -1.07811e-13, 7.11002e-16),
    19: (0.0, -8.06138e-06, -1.62754e-08, 6.41258e-11, -1.1879e-13, 7.65648e-17),
    20: (0.0, 2.73643e-06, -1.38139e-08, 2.15996e-11, 8.2856e-14, 0.0),
    23: (0.0, -1.90993e-06, -1.00835e-10, -7.87563e-12, -9.9655e-14, 1.21343e-15),
    24: (0.0, -3.62666e-06, -1.03642e-08, 1.32309e-10, -9.0693e-13, 3.6518e-15),
}  # fmt: skip


def rows(d5, d12, d22, d24, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (313.5371, 1.5, (1.84666, 23.78)),  # 1
        (99.2888, 6.4887, (1.883, 40.8)),
        (697.1234, 0.2, None),
        (67.8579, 6.6276, (1.618, 63.39)),
        (211.3308, d5, None),  # 5
        (185.5343, 1.4, (1.80139, 45.45)),
        (18.2671, 9.6435, None),
        (-99.2772, 1.3, (1.6993, 51.11)),
        (26.2105, 10.0, (1.7495, 35.28)),
        (-39.0628, 1.321, None),  # 10
        (-27.8901, 1.5, (1.59201, 67.02)),
        (-50.9104, d12, None),
        (INF, 1.2, None),  # 13: stop
        (85.7451, 2.3031, (1.61881, 63.85)),
        (-776.7378, 9.8288, None),  # 15
        (54.21, 7.679, (1.59282, 68.62)),
        (-25.5578, 1.2, (1.85026, 32.27)),
        (-33.1229, 0.2, None),
        (547.9488, 1.5, (1.73077, 40.51)),
        (28.7932, 0.2, None),  # 20
        (26.0335, 7.8707, (1.59282, 68.62)),
        (-56.7976, d22, None),
        (129.0533, 1.0, (1.861, 37.1)),
        (24.5284, d24, None),
        (43.1237, 9.4497, (1.56732, 42.82)),  # 25
        (-35.6052, 1.4436, None),
        (783.3285, 0.8, (1.59282, 68.62)),
        (45.7837, 7.3325, None),
        (-22.709, 0.8, (1.8919, 37.13)),
        (-36.7314, d30, None),  # 30
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11143852B2/embodiment-6")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
