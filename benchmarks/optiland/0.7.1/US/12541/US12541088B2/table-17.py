"""US12541088B2/table-17: camera lens, 7 elements, 1 mm, f/5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 5.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2229, (1.768, 71.7)),  # 1
    (INF, 0.1783, None),
    (3.0739, 0.2853, (1.90043, 37.37)),
    (0.9405, 0.2585, None),
    (INF, 0.4689, (1.88299, 40.78)),  # 5
    (INF, 0.015, None),
    (INF, 0.5321, (1.88299, 40.78)),
    (INF, 0.7461, (1.88299, 40.78)),
    (INF, 0.5616, (1.88299, 40.78)),
    (INF, 0.0312, None),  # 10: stop
    (INF, 0.5081, (2.00069, 25.46)),
    (-3.4741, 0.5438, None),
    (1.6947, 0.6686, (1.5168, 64.2)),
    (-1.6947, 0.3388, (1.673, 38.26)),
    (1.9871, 0.1694, None),  # 15
    (INF, 0.7399, (1.72916, 54.68)),
    (-1.8971, 0.0891, None),
    (2.7039, 0.7934, (1.772, 49.98)),
    (-2.7039, 0.2585, (1.89286, 20.36)),
    (INF, 0.3331, None),  # 20
    (INF, 1.6938, (2.001, 29.13)),
    (INF, -0.024269, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-17")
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
