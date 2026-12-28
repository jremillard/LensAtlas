"""US5745306A/embodiment-2: camera lens, 11 elements, 490 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 490 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 4.0, (1.5168, 64.1)),  # 1
    (INF, 1.0, None),
    (187.7545, 15.2, (1.49782, 82.52)),
    (-1311.4956, 1.8, None),
    (212.8668, 14.2, (1.49782, 82.52)),  # 5
    (-652.4568, 1.7, None),
    (-612.9315, 5.9, (1.80218, 44.69)),
    (363.4033, 102.8, None),
    (103.6178, 4.9, (1.65844, 50.84)),
    (58.022, 15.3, (1.49782, 82.52)),  # 10
    (559.6899, 39.9396, None),
    (-4667.8195, 3.0, (1.772789, 49.45)),
    (104.0183, 3.54, None),
    (-158.2754, 4.8, (1.84666, 23.82)),
    (-68.336, 3.0, (1.518601, 69.98)),  # 15
    (94.797, 19.2602, None),
    (INF, 2.0, None),  # 17: stop
    (215.065, 5.4, (1.518601, 69.98)),
    (-110.5814, 1.479, None),
    (-67.4745, 3.5, (1.80454, 39.61)),  # 20
    (-192.317, 7.4, None),
    (-5088.9661, 5.9, (1.518601, 69.98)),
    (-75.9168, 40.4, None),
    (INF, 5.0, None),
    (INF, 2.0, (1.5168, 64.1)),  # 25
    (INF, 113.7034, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5745306A/embodiment-2")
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
