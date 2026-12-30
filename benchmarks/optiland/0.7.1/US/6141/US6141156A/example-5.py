"""Zoom lens, 16 elements, 82 to 390 mm, f/4.6 to 5.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d19, d24, d27
    1: (3.81635, 29.713, 9.09357, 32.78273, 26.87093, 41.182766),
    2: (43.90264, 15.75413, 23.05245, 22.30105, 18.00315, 60.532285),
    3: (62.91385, 3.13367, 35.67291, 28.96372, 2.57985, 69.293116),
}


def rows(d5, d12, d17, d19, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (115.3536, 3.6, 1.805182),  # 1
        (77.5348, 11.5, 1.49782),
        (-649.6334, 0.2, None),
        (139.0226, 5.7, 1.49782),
        (-3395.8712, d5, None),  # 5
        (-235.9202, 1.5, 1.64),
        (150.2688, 4.5405, None),
        (-106.9616, 1.5, 1.64),
        (39.8871, 4.0, 1.805182),
        (105.5047, 5.9488, None),  # 10
        (-88.6768, 1.5, 1.64),
        (1433.0844, d12, None),
        (66.3747, 4.5, 1.5168),
        (-243.4845, 0.2, None),
        (78.0076, 5.1, 1.5168),  # 15
        (-134.8971, 1.7, 1.80384),
        (-921.5024, d17, None),
        (-41.7773, 2.5, 1.5168),
        (-55.4641, d19, None),
        (80.3432, 1.5, 1.805182),  # 20
        (34.4733, 4.9, 1.5168),
        (-171.7238, 0.2, None),
        (43.3358, 2.8, 1.5168),
        (1575.7021, d24, None),
        (-72.9581, 1.5, 1.796681),  # 25
        (24.4201, 3.8, 1.805182),
        (88.3466, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6141156A/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
