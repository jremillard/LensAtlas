"""US12809137B2/example-16: zoom lens, 11 elements, 12.28 to 23.83 mm, f/4.64 to 6.24. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d8, d17, d19, d21
    1: (12.28, 4.64, 19.52, 8.63, 1.29, 6.36, 14.97),
    2: (17.37, 5.33, 8.1, 8.98, 2.58, 3.56, 19.85),
    3: (23.83, 6.24, 0.83, 7.09, 4.66, 8.27, 17.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.6777015e-04, -2.2957206e-06, 1.3277977e-08, 0.0),
    4: (0.0, 1.1992882e-04, -2.1330736e-06, -3.1526966e-08, 2.8343686e-10),
    5: (0.0, -9.360249e-05, -1.6179738e-06, -1.2503161e-08, 1.7378989e-10),
    6: (0.0, -9.6608503e-05, -1.4574428e-06, 8.406237e-09, 2.5478204e-13),
    7: (0.0, -1.8431456e-04, -2.9637152e-06, 4.266633e-08, -2.2698593e-09),
    8: (0.0, -1.4402061e-04, -3.2736086e-06, 9.7442379e-08, -3.1564561e-09),
    17: (0.0, 1.7152636e-04, 1.765074e-06, 3.1550724e-08, 1.9541e-10),
}  # fmt: skip


def rows(d6, d8, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (107.9316, 1.0001, (1.48749, 70.24)),  # 1
        (12.4999, 3.3191, None),
        (29.6661, 1.0554, (1.53409, 55.87)),
        (9.7183, 7.5555, None),
        (-51.1177, 2.749, (1.66121, 20.35)),  # 5
        (-39.0384, d6, None),
        (-210.6221, 2.0002, (1.53409, 55.87)),
        (-16.4519, d8, None),
        (INF, 0.05, None),  # 9: stop
        (9.0618, 3.76, (1.43875, 94.66)),  # 10
        (-9.8676, 0.6251, (1.95375, 32.32)),
        (16.2074, 0.0502, None),
        (14.357, 3.2006, (1.71736, 29.52)),
        (-10.6426, 0.8317, None),
        (881.5853, 2.5099, (1.497, 81.54)),  # 15
        (-8.74, 0.5001, (1.804, 46.53)),
        (-22.8093, d17, None),
        (-32.0621, 0.4426, (1.77535, 50.31)),
        (15.0724, d19, None),
        (78.1026, 1.7502, (1.48749, 70.24)),  # 20
        (-46.5828, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-16")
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
