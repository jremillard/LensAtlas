"""US12541088B2/table-3: camera lens, 7 elements, 1 mm, f/5.5. Optiland 0.7.1.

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
    (INF, 0.2147, (1.768, 71.7)),  # 1
    (INF, 0.1717, None),
    (2.9606, 0.2748, (1.90043, 37.37)),
    (0.9059, 0.249, None),
    (INF, 0.4096, (2.001, 29.13)),  # 5
    (INF, 0.0142, None),
    (INF, 0.5162, (2.001, 29.13)),
    (INF, 0.7051, (2.001, 29.13)),
    (INF, 0.5152, (2.001, 29.13)),
    (INF, 0.0301, None),  # 10: stop
    (INF, 0.4894, (2.00069, 25.46)),
    (-3.3461, 0.5238, None),
    (1.6323, 0.644, (1.5168, 64.2)),
    (-1.6323, 0.3263, (1.673, 38.26)),
    (1.9139, 0.1631, None),  # 15
    (INF, 0.7127, (1.72916, 54.68)),
    (-1.8272, 0.0859, None),
    (2.6042, 0.7642, (1.772, 49.98)),
    (-2.6042, 0.249, (1.89286, 20.36)),
    (INF, 0.3664, None),  # 20
    (INF, 1.6314, (2.001, 29.13)),
    (INF, -0.025222, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12541088B2/table-3")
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
