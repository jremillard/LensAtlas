"""US8964302B2/example-5: zoom lens, 13 elements, 4.004 to 19.235 mm, f/3.8 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21
    1: (4.004, 3.802, 44.05, 0.335, 7.59, 10.487, 2.986),
    2: (8.776, 4.168, None, 5.176, 2.75, 6.874, 6.599),
    3: (19.235, 5.801, None, 7.625, 0.3, 2.0, 11.473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.0414e-04, 4.2873e-08, 4.3869e-08, -3.3516e-10),
    8: (0.0, -9.0184e-05, 8.8348e-07, 4.8897e-09, 2.3327e-10),
    9: (0.0, 2.8625e-04, -2.096e-05, 2.103e-06, -4.2917e-08),
    10: (0.0, -7.8789e-04, -5.8896e-05, 7.2081e-06, -2.9409e-07),
    14: (0.0, -3.3808e-05, -8.6158e-05, 1.6278e-05, -1.0033e-06),
    15: (0.0, 1.9302e-04, -8.2796e-05, 1.5729e-05, -1.0027e-06),
    17: (0.0, 1.6857e-04, 3.6653e-06, 3.6076e-07, 2.7391e-10),
    21: (0.0, 1.3951e-03, 3.0788e-05, -1.2324e-07, 1.4999e-07),
    24: (0.0, -2.9042e-04, -7.2332e-06, -8.0015e-07, 3.8664e-08),
    27: (0.0, 4.1414e-04, -1.6985e-05, -3.7638e-07, 9.811e-09),
}  # fmt: skip


def rows(d8, d13, d16, d21):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (54.422, 0.5, (2.00069, 25.46)),  # 1
        (8.593, 2.0, None),
        (INF, 7.6, (2.001, 29.13)),
        (INF, 0.1, None),
        (19.691, 2.02, (1.61881, 63.85)),  # 5
        (-20.769, 0.1, None),
        (25.631, 1.648, (1.72903, 54.04)),
        (-36.266, d8, None),
        (-16.964, 0.5, (1.88202, 37.22)),
        (5.451, 0.822, None),  # 10
        (-15.802, 0.4, (1.91082, 35.25)),
        (8.428, 1.199, (1.94595, 17.98)),
        (-27.327, d13, None),
        (10.662, 1.12, (1.59201, 67.02)),
        (-32.557, 0.2, None),  # 15
        (INF, d16, None),  # 16: stop
        (7.135, 1.97, (1.72903, 54.04)),
        (-77.858, 0.4, (1.84666, 23.78)),
        (12.71, 0.5, None),
        (10.154, 1.5, (1.497, 81.61)),  # 20
        (-163.82, d21, None),
        (-12.802, 0.5, (2.0033, 28.27)),
        (11.284, 0.906, None),
        (17.205, 1.705, (1.52559, 56.46)),
        (-13.447, 2.3, None),  # 25
        (13.106, 2.37, (1.51633, 64.14)),
        (-16.204, 1.4, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 30
        (INF, 0.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964302B2/example-5")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
