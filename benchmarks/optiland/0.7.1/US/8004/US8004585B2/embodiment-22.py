"""US8004585B2/embodiment-22: zoom lens, 12 elements, 12.369 to 58.199 mm, f/3.57 to 5.78. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d17, d23
    1: (12.3694, 3.56734, 43.4525, 0.8, 15.3235, 2.3385, 4.1662, 14.251624),
    2: (26.8235, 4.75407, None, 12.2022, 6.3161, 4.5843, 1.575, 25.648496),
    3: (58.1992, 5.78285, None, 26.0988, 1.2987, 3.8822, 1.1381, 38.096203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 6.10086e-06, -2.02053e-07, -2.99368e-09, 0.0, 0.0),
    12: (0.0, -1.33328e-05, 5.11687e-07, 4.90565e-08, 0.0, 0.0),
    13: (0.0, 1.10487e-05, 9.31836e-08, 5.77089e-08, 0.0, 0.0),
    20: (0.0, -1.39315e-04, -2.38804e-06, 4.02673e-08, -1.43563e-09, 1.91908e-11),
}  # fmt: skip


def rows(d5, d11, d13, d17, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (103.9551, 1.2, (1.84666, 23.8)),  # 1
        (52.0329, 3.5059, (1.72916, 54.7)),
        (259.3739, 0.1, None),
        (44.1229, 3.3166, (1.72916, 54.7)),
        (138.9186, d5, None),  # 5
        (35.0, 0.7, (1.90366, 31.3)),
        (9.0908, 5.723, None),
        (-20.8704, 1.1, (1.68966, 53)),
        (25.4761, 0.4852, None),
        (20.6147, 2.0562, (1.94595, 18)),  # 10
        (222.9076, d11, None),
        (43.0046, 1.5948, (1.66547, 55.2)),
        (-28.2811, d13, None),
        (INF, 0.8, None),  # 14: stop
        (9.5442, 3.669, (1.5168, 64.2)),  # 15
        (-28.877, 0.606, (1.80611, 40.7)),
        (11.9027, d17, None),
        (12.9273, 3.2995, (1.48749, 70.4)),
        (-19.1467, 2.6261, None),
        (-63.906, 1.1, (1.84666, 23.8)),  # 20
        (19.0198, 4.4541, None),
        (23.6682, 2.7876, (1.71736, 29.5)),
        (-500.0, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-22")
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
