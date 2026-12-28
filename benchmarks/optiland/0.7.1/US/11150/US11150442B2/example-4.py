"""US11150442B2/example-4: zoom lens, 13 elements, 9 to 119.955 mm, f/4.12 to 6.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d23, d28
    1: (8.9996, 4.12186, 39.7843, 0.7669, 26.0974, 5.1117, 7.3902, 4.5309, 0.02848),
    2: (32.7549, 5.13081, 13.5146, 17.2917, 7.6014, 7.9921, 19.1248, 3.4267, 0.02079),
    3: (119.9549, 6.63113, 3.7437, 37.3441, 1.0, 2.5908, 38.2741, 2.0274, -0.00214),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.51393e-06, 5.14509e-07, -6.86804e-09, 2.42463e-11),
    7: (-0.571429, 5.21358e-05, 3.72183e-07, 3.76208e-08, -4.69665e-10),
    13: (0.0, 1.82787e-04, 3.97436e-06, 1.30281e-08, 4.07741e-09),
    14: (0.0, 2.79661e-04, 4.22249e-06, 2.31159e-08, 5.66638e-09),
    18: (0.0, -2.35915e-05, -7.16537e-07, -1.91199e-08, -5.37923e-09),
    19: (0.0, 1.13243e-04, 7.12985e-08, -1.26835e-08, -3.29054e-09),
    20: (0.0, -6.64275e-04, 3.05738e-05, -9.60485e-07, 1.84753e-08),
    21: (0.0, -7.61401e-04, 3.41358e-05, -1.09105e-06, 2.15502e-08),
    22: (0.0, -2.2925e-04, -1.16816e-06, 6.63863e-08, -3.57365e-10),
    23: (-0.823433, 3.71099e-06, 4.80031e-08, 2.50297e-08, -1.02852e-10),
    24: (0.0, 1.0779e-03, -8.13128e-06, 6.39057e-08, -2.54883e-10),
    25: (0.0, 6.00693e-04, -5.44287e-06, 1.14595e-08, -8.48471e-11),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (73.1584, 1.0577, (1.90366, 31.3)),  # 1
        (38.5622, 4.2717, (1.59282, 68.6)),
        (14342.0994, 0.15, None),
        (38.1827, 3.1509, (1.59282, 68.6)),
        (165.5493, d5, None),  # 5
        (-174.3082, 0.7, (1.80998, 40.9)),
        (9.4053, 4.7024, None),
        (-25.7234, 0.5, (1.834, 37.3)),
        (66.9981, 0.1664, None),
        (25.5291, 2.0, (1.94595, 18)),  # 10
        (-98.0145, d11, None),
        (INF, 1.0, None),  # 12: stop
        (11.9634, 2.0163, (1.80998, 40.9)),
        (28.0179, 1.4719, None),
        (204.1735, 2.6088, (1.497, 81.6)),  # 15
        (-6.8179, 0.3, (1.8061, 33.3)),
        (-20.2583, 1.0794, None),
        (-21.3163, 1.5187, (1.55332, 71.7)),
        (-9.2034, d19, None),
        (19.7729, 0.6, (1.7701, 49.8)),  # 20
        (10.7594, d21, None),
        (-54.2615, 3.8079, (1.5338, 55.6)),
        (-10.659, d23, None),
        (-10.6308, 1.7616, (1.5338, 55.6)),
        (-25.3338, 0.15, None),  # 25
        (INF, 0.9, (1.5168, 64.2)),
        (INF, 2.18, None),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150442B2/example-4")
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
