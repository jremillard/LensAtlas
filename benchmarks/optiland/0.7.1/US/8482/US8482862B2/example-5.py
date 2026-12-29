"""US8482862B2/example-5: microscope zoom lens, 14 elements, 50.4 to 806.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d18
    1: (3.18383, 1.6437, 51.9085, 61.5685, 2.5104),
    2: (11.3109, 40.851, 12.7012, 35.2907, 28.7882),
    3: (19.2504, 52.8087, 0.7435, 3.2384, 60.8405),
}


def rows(d5, d12, d13, d18):
    """Radius, thickness, index."""
    return [
        (53.8702, 3.0654, 1.83481),  # 1
        (31.6153, 3.2177, 1.49782),
        (-228.38, 0.15, None),
        (28.7188, 1.8757, 1.49782),
        (35.1807, d5, None),  # 5
        (-115.122, 1.0, 1.804),
        (14.6475, 2.3715, None),
        (-35.7682, 1.0, 1.804),
        (109.2343, 0.15, None),
        (26.3386, 2.8565, 1.738),  # 10
        (-28.2457, 1.0715, 1.5924),
        (-55.9329, d12, None),
        (INF, d13, None),
        (144.2578, 5.0, 1.56907),
        (-106.328, 2.7622, None),  # 15
        (82.6294, 5.0, 1.738),
        (29.5478, 2.9283, 1.56907),
        (-88.9623, d18, None),
        (-77.9499, 1.0, 1.67),
        (27.0867, 2.1691, 1.749505),  # 20
        (95.2686, 8.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),
        (-150.0, 2.0, None),
        (INF, 22.0, 1.56883),  # 25
        (INF, 183.44521, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8482862B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
