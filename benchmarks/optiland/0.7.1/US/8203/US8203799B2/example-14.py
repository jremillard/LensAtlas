"""US8203799B2/example-14: zoom lens, 14 elements, 5.106 to 24.95 mm, f/3.65 to 4.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d24, d26
    1: (5.10614, 3.648, 40.6, 0.46186, 8.89928, 4.72521, 3.70491, 2.19892),
    2: (11.31124, 4.2307, 18.5, 5.35535, 4.00592, 3.36808, 2.8441, 4.41676),
    3: (24.95003, 4.9, 8.9, 9.00888, 0.35227, 1.09372, 0.98495, 8.55038),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.7862e-05, 3.8648e-07, 1.3961e-08, -1.4014e-10),
    2: (0.0, -1.2432e-04, 3.3187e-06, -1.4891e-08, 2.5961e-10),
    5: (0.0, -2.9357e-04, -1.0229e-08, -8.8546e-10, -9.3778e-11),
    6: (0.0, -7.0547e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.6118e-06, -2.1018e-07, 6.2962e-09, -8.1553e-11),
    10: (0.0, 3.2985e-03, -8.8576e-05, 1.3222e-06, -9.3772e-09),
    11: (0.0, 2.771e-03, -1.0844e-04, 0.0, 0.0),
    12: (0.0, 2.7007e-03, -6.0056e-05, 0.0, 0.0),
    18: (0.0, -1.5988e-04, 2.2309e-05, 0.0, 0.0),
    19: (0.0, 2.9358e-04, 1.3023e-04, 0.0, 0.0),
    23: (0.0, -1.1892e-03, -5.828e-06, 0.0, 0.0),
    24: (0.0, 4.0721e-04, -1.321e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d17, d24, d26):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-32.6759, 1.0, (2.0017, 20.6)),  # 1
        (24.9684, 1.3, None),
        (INF, 9.0, (1.90366, 31.32)),
        (INF, 0.2, None),
        (10.5258, 0.15, (1.63387, 23.38)),  # 5
        (12.8372, 3.6, (1.7432, 49.34)),
        (-20.4256, d7, None),
        (34.0187, 0.5, (2.0033, 28.27)),
        (5.7477, 2.0, None),
        (-7.8588, 0.6, (1.63387, 23.38)),  # 10
        (-6.7151, 0.6, (1.53071, 55.69)),
        (61.1702, 0.15, None),
        (11.0345, 1.4, (1.94595, 17.98)),
        (179.5833, d14, None),
        (9.9349, 1.1, (1.58313, 59.38)),  # 15
        (7415.6576, 0.7, None),
        (INF, d17, None),  # 17: stop
        (22.2382, 1.0, (1.51633, 64.14)),
        (-19.36, 0.5, None),
        (-6.7898, 0.5, (1.92286, 20.88)),  # 20
        (82.7698, 1.5, (1.58313, 59.38)),
        (-9.7359, 0.15, None),
        (176.4917, 2.2, (1.7432, 49.34)),
        (-5.423, d24, None),
        (311.2715, 0.6, (1.7725, 49.6)),  # 25
        (4.9849, d26, None),
        (-18.0443, 1.7465, (1.58313, 59.38)),
        (-6.7852, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.39995, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-14")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
