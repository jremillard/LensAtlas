"""US8031409B2/table-1: telephoto lens, 14 elements, 85 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 85 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.4986, 4.8, (1.772499, 49.6)),  # 1
    (-117.9415, 0.1, None),
    (44.3101, 3.0, (1.696797, 55.53)),
    (118.411, 1.3, None),
    (-190.2091, 1.3, (1.717362, 29.52)),  # 5
    (26.8256, 4.5, (1.699998, 48.08)),
    (558.6033, 2.49595, None),
    (179.5945, 1.3, (1.5168, 64.12)),
    (21.535, 3.2, None),
    (-39.8733, 1.3, (1.5168, 64.12)),  # 10
    (37.9197, 1.8, (1.84666, 23.78)),
    (122.172, 17.38925, None),
    (INF, 16.18097, None),  # 13: stop
    (55.4457, 3.0, (1.5168, 64.12)),
    (-57.4772, 0.1, None),  # 15
    (42.8755, 1.3, (1.755199, 27.51)),
    (21.4944, 4.4, (1.49782, 82.56)),
    (-142.0701, 4.99729, None),
    (-133.7831, 1.3, (1.834, 37.16)),
    (20.9234, 2.8, (1.84666, 23.78)),  # 20
    (44.2606, 7.4995, None),
    (-23.2425, 1.5, (1.518229, 58.9)),
    (-31.2679, 0.1, None),
    (88.0814, 3.5, (1.785896, 44.2)),
    (-83.7255, 41.97225, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8031409B2/table-1")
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
