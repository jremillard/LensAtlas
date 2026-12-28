"""US7006302B2/example-11: zoom lens, 8 elements, 38.818 to 144.75 mm, f/6 to 13.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (38.818, 6.0, 28.315, 5.13, 10.46, 8.0),
    2: (75.5, 9.0, 15.568, 13.02, 5.31, 23.86),
    3: (144.75, 13.24, 8.377, 18.78, 1.63, 51.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.6608e-05, -3.01173e-07, 6.30927e-08, 6.95563e-10),
    12: (0.0, 4.39188e-05, 8.28632e-07, -8.75173e-08, 3.51044e-09),
    13: (0.0, -1.46697e-05, -3.48678e-06, 3.4837e-08, -8.44257e-11),
    14: (0.0, -1.53898e-04, -3.13208e-06, 2.3072e-08, -1.23645e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-21.913, 1.2, (1.84666, 23.78)),  # 1
        (-29.024, 0.2, None),
        (22.87, 3.49, (1.497, 81.54)),
        (-82.843, d4, None),
        (INF, 1.16, None),  # 5: stop
        (-37.75, 1.1, (1.84666, 23.78)),
        (-205.201, 0.55, None),
        (44.797, 3.48, (1.61293, 37)),
        (-6.203, 1.1, (1.788, 47.37)),
        (35.802, 0.44, None),  # 10
        (26.158, 3.8, (1.58313, 59.38)),
        (-9.995, d12, None),
        (-76.181, 3.3, (1.52542, 55.78)),
        (-120.546, 2.5, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (5177.747, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-11")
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
