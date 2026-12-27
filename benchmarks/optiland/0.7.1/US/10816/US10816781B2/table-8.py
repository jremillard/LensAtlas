"""US10816781B2/table-8: zoom lens, 16 elements, 4.43 to 429.712 mm, f/2.7 to 8.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.7016, 0.75, 60.1475, 1.33023, 5.74536, 10.3295, 0.40225),
    2: (43.63, 5.08497, 68.26231, 19.05527, 16.10976, 16.66072, 1.0, 0.424888),
    3: (429.712, 8.28574, 102.51459, 3.07934, 11.63827, 46.75849, 0.98126, 0.459134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.0086, -2.7993e-05, -4.2955e-07, 1.1909e-08, 0.0),
    18: (0.0, 5.0164e-05, -4.076e-07, 1.8325e-08, -6.1745e-11),
    27: (-4.5175, 1.1021e-05, -2.3098e-07, 1.6357e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (263.0063, 2.3, (1.7859, 44.17)),  # 1
        (82.7549, 7.0, (1.437, 95.1)),
        (-1109.1351, 0.1, None),
        (85.5748, 5.8, (1.437, 95.1)),
        (520.438, 0.1, None),  # 5
        (84.6851, 5.0982, (1.4978, 82.57)),
        (302.4541, d7, None),
        (49.5072, 1.0, (1.883, 40.66)),
        (11.5546, 5.7, None),
        (-21.8668, 0.8, (1.8348, 42.73)),  # 10
        (-21914.366, 0.1, None),
        (28.1612, 3.75, (1.9229, 20.88)),
        (-46.2757, 1.5083, None),
        (-19.3983, 0.7, (1.6968, 55.46)),
        (259.7592, d15, None),  # 15
        (INF, 0.1, None),  # 16: stop
        (11.6667, 2.7, (1.5533, 71.68)),
        (8376.3479, 2.0436, None),
        (18.0472, 1.0, (1.9037, 31.31)),
        (11.0864, 2.0, None),  # 20
        (17.1967, 0.5, (1.7995, 42.09)),
        (10.6441, 3.0, (1.4978, 82.57)),
        (-28.9001, d23, None),
        (-105.3136, 2.4205, (1.5317, 48.78)),
        (-17.9207, 0.5, (1.4978, 82.57)),  # 25
        (22.981, d26, None),
        (29.1256, 2.0436, (1.5891, 61.25)),
        (-20.0, 0.5, (1.7174, 29.57)),
        (-45.0948, d29, None),
        (INF, 0.21, (1.5168, 63.88)),  # 30
        (INF, 0.85, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-8")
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
