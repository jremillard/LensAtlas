"""US11513325B2/example-8: zoom lens, 17 elements, 34.187 to 51.702 mm, f/2.44 to 2.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 6000.0
STOP = 17

POSITIONS = {  # focal length, F-number, d4, d12, d25, d35, d41
    1: (34.1871, 2.43804, 2.0, 42.7196, 2.0, 16.5, 1.005145),
    2: (41.9922, 2.48215, 15.5123, 22.4145, 7.5016, 17.7911, 1.009504),
    3: (51.7016, 2.54999, 25.9815, 2.0, 16.0149, 19.2232, 1.014999),
}


def rows(d4, d12, d25, d35, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (140.8622, 3.5, (1.80518, 25.5)),  # 1
        (70.7719, 6.6502, None),
        (72.9575, 18.7513, (1.713, 53.9)),
        (-3623.5646, d4, None),
        (99.4119, 2.8, (1.62041, 60.3)),  # 5
        (48.4716, 12.3523, None),
        (-248.1644, 2.2, (1.497, 81.6)),
        (40.5433, 11.6212, None),
        (-156.7208, 2.2, (1.497, 81.6)),
        (121.3259, 0.2, None),  # 10
        (60.4106, 9.5738, (1.53172, 48.8)),
        (-211.506, d12, None),
        (-369.7968, 2.0, (1.5168, 64.2)),
        (66.7295, 21.5137, None),
        (140.005, 4.4744, (1.738, 32.3)),  # 15
        (-207.4191, 31.7906, None),
        (INF, 35.4523, None),  # 17: stop
        (-40.6028, 2.0, (1.5168, 64.2)),
        (-87.8424, 0.2, None),
        (61053.9285, 6.9103, (1.4586, 90.2)),  # 20
        (-47.3838, 15.9819, None),
        (565.1838, 6.2096, (1.4586, 90.2)),
        (-75.0247, 2.0415, None),
        (-54.7359, 2.2, (1.62041, 60.3)),
        (-81.2972, d25, None),  # 25
        (132.4539, 6.3889, (1.4586, 90.2)),
        (-162.6264, 0.8713, None),
        (-137.1744, 2.2, (1.56732, 42.8)),
        (65.2146, 4.1341, None),
        (210.0383, 6.6735, (1.4586, 90.2)),  # 30
        (-107.3233, 3.7538, None),
        (-55.6928, 2.2, (1.57501, 41.5)),
        (-87.3895, 0.2, None),
        (108.8093, 11.7356, (1.4586, 90.2)),
        (-76.222, d35, None),  # 35
        (INF, 91.0, (1.5168, 64.2)),
        (INF, 1.0, None),
        (INF, 1.0, (1.47401, 65.4)),
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),  # 40
        (INF, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US11513325B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number))
print(json.dumps(out))
