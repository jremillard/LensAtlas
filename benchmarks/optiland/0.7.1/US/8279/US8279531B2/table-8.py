"""US8279531B2/table-8: zoom lens, 9 elements, 4.35 to 17.617 mm, f/3.42 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (4.35, 3.42015, 42.9474, 17.7546, 3.8, 2.6, 0.396382),
    2: (7.4474, 4.79568, None, 11.1758, 3.7257, 9.2531, 0.340865),
    3: (17.6174, 6.09994, None, 0.9, 8.9165, 14.3381, 0.399014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.01792e-04, -4.37333e-06, 1.6638e-08, -5.75782e-10),
    9: (-0.549906, 1.2419e-04, 1.47047e-06, -9.51055e-09, 6.33967e-09),
    14: (0.0, -8.48846e-04, -2.27336e-06, -5.96615e-07, 0.0),
    16: (0.0, -1.72324e-04, -2.8827e-05, 1.58378e-06, 0.0),
    18: (0.0, -4.38292e-05, 1.49332e-05, 1.80473e-07, 0.0),
    19: (0.0, 1.67595e-04, 2.25549e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (1001.7976, 0.7, (1.8047, 41)),  # 1
        (9.2529, 2.32, None),
        (INF, 8.76, (1.84666, 23.8)),
        (INF, 2.7179, None),
        (-6.0897, 0.4, (1.72916, 54.7)),  # 5
        (-18.9012, 1.4001, (1.84666, 23.8)),
        (-9.0779, d7, None),
        (INF, -0.2, None),  # 8: stop
        (6.773, 3.1812, (1.51443, 63.3)),
        (-39.1762, 0.7489, None),  # 10
        (25.3154, 2.2768, (1.497, 81.6)),
        (-7.1445, 0.4, (1.8061, 33.3)),
        (24.666, 0.3659, None),
        (25.8972, 2.1602, (1.51443, 63.3)),
        (-10.2908, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (11.5935, d17, None),
        (26.5807, 2.5144, (1.60602, 57.4)),
        (-12.5178, 3.0, None),
        (INF, 0.9, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8279531B2/table-8")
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
