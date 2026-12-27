"""US12809137B2/example-18: zoom lens, 12 elements, 12.26 to 25.74 mm, f/5.15 to 7.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d10, d19, d21, d23
    1: (12.26, 5.15, 17.55, 4.17, 0.08, 11.54, 12.91),
    2: (17.34, 5.84, 8.11, 2.95, 1.04, 7.45, 20.92),
    3: (25.74, 7.06, 1.78, 0.01, 1.76, 5.84, 30.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.7672566e-04, -1.3524715e-06, 2.6415974e-09, 0.0),
    6: (0.0, 7.072138e-05, 2.3166618e-07, -2.0733995e-08, -7.7103234e-11),
    7: (0.0, -2.3354429e-04, -1.0335805e-07, -8.4848505e-09, 6.0438959e-11),
    8: (0.0, -2.2587478e-04, -4.8332442e-07, 8.7439855e-09, -2.1374773e-12),
    9: (0.0, -3.8825691e-04, -4.8832035e-06, -3.5311225e-08, -5.5641473e-09),
    10: (0.0, -2.2515159e-04, -3.6869311e-06, 2.5756266e-08, -3.8154995e-09),
    19: (0.0, 1.2915608e-04, 7.474794e-07, -4.5460297e-09, 1.9541e-10),
}  # fmt: skip


def rows(d8, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (77.0925, 3.0, (1.755, 52.32)),  # 1
        (354.1374, 0.05, None),
        (152.7158, 0.9998, (1.5168, 64.2)),
        (12.4999, 5.8467, None),
        (187.576, 1.5963, (1.54436, 56.03)),  # 5
        (10.819, 4.4844, None),
        (20.881, 3.7713, (1.66121, 20.35)),
        (31.566, d8, None),
        (-24.7294, 2.4718, (1.54436, 56.03)),
        (-10.7807, d10, None),  # 10
        (INF, 4.7075, None),  # 11: stop
        (11.6866, 3.6476, (1.43875, 94.66)),
        (-8.8436, 0.487, (1.883, 39.22)),
        (267.292, 1.2121, None),
        (116.3163, 2.4521, (1.60342, 38.03)),  # 15
        (-10.3308, 0.0498, None),
        (32.7417, 2.2208, (1.52841, 76.45)),
        (-14.2566, 0.4998, (1.72916, 54.68)),
        (-33.5592, d19, None),
        (381.0956, 0.4342, (1.77535, 50.31)),  # 20
        (13.0792, d21, None),
        (-11.4008, 0.9998, (1.48749, 70.24)),
        (-13.9341, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-18")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
