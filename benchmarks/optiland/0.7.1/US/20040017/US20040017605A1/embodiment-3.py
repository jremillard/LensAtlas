"""US20040017605A1/embodiment-3: telephoto lens, 12 elements, 299.999 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 299.999 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (248.8583, 6.2258, (1.7495, 35.28)),  # 1
    (149.7739, 2.182, None),
    (133.6304, 18.5, (1.497, 81.54)),
    (-317.0995, 0.5859, None),
    (130.9539, 14.496, (1.497, 81.54)),  # 5
    (938.4581, 7.4719, None),
    (-399.8887, 6.0, (1.834, 37.16)),
    (-5911.8564, 52.2724, None),
    (-1176.4309, 9.5252, (1.84666, 23.78)),
    (-139.4432, 3.588, (1.6393, 44.87)),  # 10
    (-8552.4362, 1.2541, None),
    (-1073.3817, 3.4426, (1.6968, 55.53)),
    (93.0994, 36.8207, None),
    (86.4715, 3.5687, (1.801, 34.97)),
    (57.056, 1.6186, None),  # 15
    (58.0496, 12.1657, (1.497, 81.54)),
    (-190.395, 5.22, None),
    (INF, 12.0, None),  # 18: stop
    (-719.5271, 4.568, (1.56732, 42.82)),
    (52.1479, 10.0933, (1.8061, 40.92)),  # 20
    (529.2439, 0.5526, None),
    (68.1373, 6.3521, (1.6968, 55.53)),
    (42.0858, 96.4935, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20040017605A1/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
