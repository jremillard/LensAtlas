"""US8212913B2/table-33: zoom lens, 11 elements, 4.757 to 82.557 mm, f/2.92 to 5.07. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7567, 2.91683, 38.5428, 0.6, 29.5598, 5.7531, 6.257, 0.879794),
    2: (33.0001, 3.47905, None, 23.2693, 3.4821, 2.9568, 13.0162, 0.864279),
    3: (82.5572, 5.06796, None, 28.7251, 2.4, 23.3811, 3.4581, 0.859592),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.79995e-05, 2.21401e-07, -2.93029e-09, 2.64752e-11),
    15: (0.0, -2.84299e-04, -1.82002e-06, -3.20703e-07, 7.71955e-09),
    18: (0.0, -3.8148e-05, 1.94606e-06, -2.8914e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (42.26228, 1.15, (2.2, 24)),  # 1
        (29.58825, 5.2766, (1.497, 81.6)),
        (409.30698, 0.15, None),
        (27.49451, 3.8724, (1.75375, 48.2)),
        (73.18604, d5, None),  # 5
        (29.00749, 0.7, (2, 40)),
        (8.5175, 4.4, None),
        (-21.83943, 0.8, (1.78385, 43.7)),
        (13.18575, 1.3967, None),
        (18.56196, 1.676, (1.99537, 20.7)),  # 10
        (-290.97026, d11, None),
        (INF, 1.2, None),  # 12: stop
        (8.73101, 1.5491, (1.70451, 55)),
        (134.42539, 1.9166, None),
        (10.87085, 1.8983, (1.73241, 52.3)),  # 15
        (-9.41755, 0.45, (1.74673, 33.9)),
        (6.48549, d17, None),
        (13.62788, 2.5, (1.487, 70.4)),
        (-12.50777, 0.45, (1.83294, 27.9)),
        (-20.88993, d20, None),  # 20
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-33")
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
