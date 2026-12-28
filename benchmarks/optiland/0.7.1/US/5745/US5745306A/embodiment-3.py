"""US5745306A/embodiment-3: camera lens, 10 elements, 588 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 588 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.5168, 64.1)),  # 1
    (INF, 1.2, None),
    (247.184, 18.3, (1.49782, 82.52)),
    (-702.03, 0.2, None),
    (217.555, 19.8, (1.49782, 82.52)),  # 5
    (-491.808, 2.5, None),
    (-463.433, 6.5, (1.804109, 46.54)),
    (388.465, 154.5, None),
    (104.65, 5.5, (1.804109, 46.54)),
    (68.001, 14.9, (1.49782, 82.52)),  # 10
    (7079, 33.4177, None),
    (524.96, 2.8, (1.787971, 47.47)),
    (93.816, 3.4, None),
    (-284.159, 5.7, (1.805182, 25.41)),
    (-64.019, 2.8, (1.64, 60.03)),  # 15
    (86.558, 16.5738, None),
    (112.205, 7.0, (1.518601, 69.98)),
    (-83.713, 3.5, (1.80384, 33.89)),
    (-160.774, 2.7, None),
    (INF, 36.5, None),  # 20: stop
    (INF, 2.0, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 115.6862, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5745306A/embodiment-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
