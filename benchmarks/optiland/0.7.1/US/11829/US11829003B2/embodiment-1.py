"""US11829003B2/embodiment-1: camera lens, 10 elements, 70 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent
EPD = 70 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.1102, 6.949, (1.92286, 20.88)),  # 1
    (158.4905, 0.1, None),
    (27.8257, 6.849, (1.497, 81.61)),
    (2251.825, 1.3, (1.92286, 20.88)),
    (21.2169, 1.431, None),  # 5
    (27.3929, 4.185, (1.7725, 49.62)),
    (185.9536, 1.25809, None),
    (458.1062, 1.3, (1.713, 53.94)),
    (24.8847, 7.57448, None),
    (INF, 1.5, None),  # 10: stop
    (63.7961, 1.3, (1.92286, 20.88)),
    (23.906, 3.451, (1.7725, 49.62)),
    (122.1607, 11.703, None),
    (-49.2877, 1.3, (1.497, 81.61)),
    (-139.694, 0.1, None),  # 15
    (100.9414, 4.823, (2.001, 29.13)),
    (-40.1384, 6.469, None),
    (-31.1879, 1.3, (1.54072, 47.2)),
    (-267.223, 18.419, None),
    (INF, 2.5, (1.5168, 64.2)),  # 20
    (INF, 0.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11829003B2/embodiment-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
