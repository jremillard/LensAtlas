"""US10816781B2/table-9: zoom lens, 17 elements, 4.43 to 429.72 mm, f/2.92 to 8.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d31, d35
    1: (4.43, 2.92486, 0.75, 65.74525, 2.75173, 5.38192, 9.29589, 0.1, 0.401512),
    2: (43.631, 5.69847, 67.31512, 22.59867, 14.55177, 20.23914, 1.21841, 0.37749, 0.413675),
    3: (429.72, 8.77338, 100.20497, 1.0, 30.65337, 24.82268, 0.3, 1.09589, 0.420287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0048, -2.5489e-05, -3.9473e-07, 9.6614e-09, 0.0),
    18: (0.0, 3.9703e-05, -3.5578e-07, 1.579e-08, -6.1745e-11),
    27: (0.0, -2.7472e-05, 6.8463e-07, -1.6469e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d31, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (185.9259, 2.3, (1.900433, 37.37)),  # 1
        (93.7725, 7.0058, (1.437001, 95.1)),
        (-2966.296, 0.1, None),
        (90.7425, 5.163, (1.437001, 95.1)),
        (576.7002, 0.1, None),  # 5
        (91.5818, 4.5, (1.49782, 82.57)),
        (271.0724, d7, None),
        (85.5699, 1.0, (1.883, 40.66)),
        (13.726, 8.0241, None),
        (-25.3126, 0.8, (1.83481, 42.73)),  # 10
        (100.2702, 0.1, None),
        (32.0359, 3.4979, (1.92286, 20.88)),
        (-40.2295, 1.9112, None),
        (-20.0004, 0.7, (1.696802, 55.46)),
        (534.4663, d15, None),  # 15
        (INF, 0.1, None),  # 16: stop
        (11.8578, 2.7, (1.553319, 71.68)),
        (358.4613, 2.0, None),
        (15.5677, 1.0, (1.903658, 31.31)),
        (11.2909, 1.5, None),  # 20
        (18.2012, 0.5, (1.79952, 42.09)),
        (9.1742, 3.0523, (1.49782, 82.57)),
        (-39.5155, d23, None),
        (-147.7108, 2.5218, (1.53172, 48.78)),
        (-28.3514, 0.5, (1.49782, 82.57)),  # 25
        (21.1401, d26, None),
        (38.0765, 2.0, (1.58913, 61.25)),
        (-20.0, 0.5, (1.71736, 29.57)),
        (-34.6793, d29, None),
        (-35.0, 1.1441, (1.49782, 82.57)),  # 30
        (-30.0, d31, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.85, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-9")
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
