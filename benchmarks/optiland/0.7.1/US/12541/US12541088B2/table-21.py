"""US12541088B2/table-21: camera lens, 8 elements, 1 mm, f/5.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 5.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.2136, (1.768, 71.7)),  # 1
    (INF, 0.1709, None),
    (2.946, 0.2734, (1.90043, 37.37)),
    (0.9014, 0.2478, None),
    (INF, 0.4075, (2.001, 29.13)),  # 5
    (INF, 0.0142, None),
    (INF, 0.5136, (2.001, 29.13)),
    (INF, 0.7016, (2.001, 29.13)),
    (INF, 0.5126, (2.001, 29.13)),
    (INF, 0.0299, None),  # 10: stop
    (INF, 0.4956, (2.00069, 25.46)),
    (-3.3296, 0.487, None),
    (1.6242, 0.6066, (1.5168, 64.2)),
    (-1.6242, 0.2563, (1.673, 38.26)),
    (1.9045, 0.1623, None),  # 15
    (-8.262, 0.5554, (1.75914, 52.09)),
    (-1.068, 0.2563, (1.72916, 43.22)),
    (-1.7399, 0.0854, None),
    (2.5914, 0.9483, (1.772, 49.98)),
    (-2.5914, 0.2734, (1.89286, 20.36)),  # 20
    (INF, 0.3652, None),
    (INF, 1.6234, (2.001, 29.13)),
    (INF, -0.02536, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-21")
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
