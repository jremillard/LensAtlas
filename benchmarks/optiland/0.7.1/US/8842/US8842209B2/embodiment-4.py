"""US8842209B2/embodiment-4: zoom lens, 18 elements, 12.421 to 96.49 mm, f/4.15 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d16, d24, d27, d30
    1: (12.421, 4.15057, 42.0524, 0.7, 28.4054, 10.193, 1.9403, 4.3496, 14.745744),
    2: (34.6215, 5.00052, None, 14.228, 14.8773, 1.5507, 2.6264, 12.3059, 14.795942),
    3: (96.4904, 5.80109, None, 28.1038, 1.0, 0.7, 3.5228, 12.2617, 14.6734),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.74947e-05, -2.09788e-07, 8.93059e-10, -1.6166e-12),
    19: (0.0, -6.64026e-05, -6.57813e-07, -6.05933e-09, 2.74129e-11),
    22: (0.0, -7.2678e-05, -2.21182e-07, 1.30443e-08, -2.55039e-10),
    27: (0.0, 2.82379e-05, -1.51899e-07, -5.45314e-09, -1.86821e-11),
    28: (0.0, 7.70472e-05, 7.88083e-07, -7.69568e-09, 7.00192e-11),
}  # fmt: skip


def rows(d5, d13, d16, d24, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (88.4338, 1.5, (1.84666, 23.8)),  # 1
        (43.4112, 7.766, (1.497, 81.6)),
        (-257.8962, 0.2, None),
        (35.7377, 4.0866, (1.79646, 46.8)),
        (105.9926, d5, None),  # 5
        (-1972.3468, 0.1, (1.51358, 51.6)),
        (295.6791, 1.0, (1.91082, 35.2)),
        (11.8054, 6.6499, None),
        (-21.4525, 0.6, (1.91082, 35.2)),
        (190.3379, 0.2, None),  # 10
        (50.8039, 5.4384, (1.94595, 18)),
        (-43.5456, 0.55, (1.91082, 35.2)),
        (-46.0892, d13, None),
        (INF, 1.8209, None),  # 14: stop
        (25.4983, 0.784, (1.92286, 20.9)),  # 15
        (27.9069, d16, None),
        (11.1898, 3.5833, (1.51329, 56.7)),
        (-592.2295, 0.2, None),
        (15.2621, 2.3783, (1.58313, 59.5)),
        (-130.0803, 0.55, (1.91082, 35.2)),  # 20
        (11.1385, 1.3, None),
        (16.9891, 4.4334, (1.58913, 61.3)),
        (-11.4847, 0.5, (1.83509, 26.1)),
        (-17.3647, d24, None),
        (45.7516, 1.708, (1.92286, 20.9)),  # 25
        (-29.3397, 0.8, (1.88202, 37.2)),
        (12.1192, d27, None),
        (-88.0834, 5.999, (1.58597, 39.1)),
        (-10.0492, 0.7, (1.9998, 26.5)),
        (-21.5493, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8842209B2/embodiment-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
