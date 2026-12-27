"""US12541088B2/table-7: camera lens, 7 elements, 1 mm, f/5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 5.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2018, (1.768, 71.7)),  # 1
    (INF, 0.1614, None),
    (4.2121, 0.2341, (1.90043, 37.37)),
    (0.908, 0.2187, None),
    (INF, 0.385, (2.0509, 26.94)),  # 5
    (INF, 0.0134, None),
    (INF, 0.4852, (2.0509, 26.94)),
    (INF, 0.6628, (2.0509, 26.94)),
    (INF, 0.4842, (2.0509, 26.94)),
    (INF, 0.0282, None),  # 10: stop
    (INF, 0.5165, (2.1042, 17.02)),
    (-3.2759, 0.544, None),
    (-4.388, 0.686, (1.62299, 58.16)),
    (-0.7691, 0.234, (1.89286, 20.36)),
    (-1.3405, 0.0807, None),  # 15
    (9.705, 0.6215, (1.48749, 70.24)),
    (-4.497, 0.0807, None),
    (-817.1592, 0.2904, (1.62004, 36.26)),
    (2.5754, 0.6051, (1.755, 52.32)),
    (-13.4127, 0.8639, None),  # 20
    (INF, 1.5334, (2.001, 29.13)),
    (INF, -0.026756, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-7")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
