"""US8780451B2/embodiment-1: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (14.4901, 3.64054, 40.5973, 17.8853, 1.9392, 5.0745, 14.198765),
    2: (24.234, 5.30513, None, 6.8869, 8.0113, 5.1018, 14.198499),
    3: (40.5304, 5.82425, None, 0.6, 17.2462, 7.0529, 14.197943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.069e-04, -1.23164e-06, 3.36463e-09, 8.54528e-13),
    2: (0.0, -5.29613e-05, 1.38564e-06, -2.42278e-08, -9.75451e-11),
    3: (0.0, -2.7182e-04, 1.40876e-06, 0.0, 0.0),
    4: (0.0, -2.56009e-04, 1.0032e-06, 0.0, 0.0),
    5: (0.0, -6.09544e-05, -5.78175e-08, 0.0, 0.0),
    6: (0.0, 7.98019e-05, -3.37082e-07, 1.48113e-08, -2.44475e-10),
    11: (0.0, -1.28683e-05, -7.75752e-07, 1.15009e-07, -3.34531e-09),
    14: (0.0, -1.94531e-04, 2.03325e-08, 0.0, 0.0),
    15: (0.0, -1.89186e-04, 6.83816e-08, 0.0, 0.0),
    16: (0.0, -2.43333e-05, 2.10209e-07, -1.20236e-09, 3.61521e-12),
    17: (0.0, -3.55533e-05, 1.46031e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (7246.0782, 0.8, (1.772, 50)),  # 1
        (9.7663, 3.7747, None),
        (15.6104, 1.7513, (2.0017, 20.6)),
        (23.5999, d4, None),
        (10.995, 2.3288, (1.69385, 53.1)),  # 5
        (-46.8423, 1.3964, None),
        (INF, 2.0, None),  # 7: stop
        (81.4773, 0.4, (1.85026, 32.3)),
        (6.7896, 2.7225, (1.497, 81.6)),
        (-14.4341, 0.5, None),  # 10
        (-52.8635, 1.1801, (1.81, 41)),
        (-21.5583, 0.3, (1.48749, 70.4)),
        (46.4487, d13, None),
        (1000.0, 0.6, (1.772, 50)),
        (15.4545, d15, None),  # 15
        (38.4791, 3.7171, (1.854, 40.4)),
        (-48.718, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8780451B2/embodiment-1")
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
