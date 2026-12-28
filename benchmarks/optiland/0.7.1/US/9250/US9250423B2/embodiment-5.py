"""US9250423B2/embodiment-5: zoom lens, 12 elements, 45.399 to 143.999 mm, f/4.16 to 5.73. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.3992, 4.16016, 13.4596, 6.1405, 17.4135, 1.5296, 17.9029, 0.45),
    2: (80.8542, 5.26281, 7.5471, 20.6704, 7.4566, 4.2281, 17.6768, 7.9342),
    3: (143.9986, 5.72717, 4.2736, 43.7596, 0.7128, 1.8038, 22.118, 12.6612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.26607e-05, -1.30986e-09, -2.91153e-10, 1.7938e-12),
    16: (0.0, 1.30836e-05, -2.06152e-07, 6.9898e-09, -7.37104e-11),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (51.1849, 1.1, (1.8061, 33.3)),  # 1
        (33.7608, 4.2191, (1.5168, 64.2)),
        (-270.0544, d3, None),
        (-154.8818, 0.7, (1.8061, 33.3)),
        (16.1619, 2.2314, (1.94595, 18)),  # 5
        (51.5285, 1.1424, None),
        (-56.4033, 0.7, (1.72825, 28.3)),
        (76.0655, d8, None),
        (20.7663, 3.0316, (1.80998, 40.9)),
        (-112.8143, 0.3098, None),  # 10
        (13.9246, 3.5197, (1.72916, 54.7)),
        (-143.3072, 1.4653, (2.001, 29.1)),
        (11.1992, 3.6692, None),
        (INF, 2.5885, None),  # 14: stop
        (22.235, 1.9527, (1.5176, 63.5)),  # 15
        (-81.1935, d16, None),
        (40.2785, 0.6, (1.7725, 49.6)),
        (17.3496, d18, None),
        (-22.9662, 0.7, (1.48749, 70.4)),
        (-49.5464, d20, None),  # 20
        (-64.502, 2.1358, (1.84666, 23.8)),
        (-27.9623, 18.3981, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250423B2/embodiment-5")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
