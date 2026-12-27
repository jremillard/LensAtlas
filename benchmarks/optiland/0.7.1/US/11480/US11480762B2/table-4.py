"""US11480762B2/table-4: camera lens, 8 elements, 25 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 25 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-186.573, 2.0, (1.73608, 42.4)),  # 1
    (26.486, 13.13, None),
    (75.241, 4.74, (1.73608, 42.4)),
    (-101.659, 0.5, None),
    (37.021, 5.36, (1.82807, 30)),  # 5
    (-186.219, 0.5, None),
    (19.266, 6.08, (1.73608, 42.4)),
    (154.793, 3.0, (1.8843, 20.4)),
    (14.729, 4.28, None),
    (INF, 2.11, None),  # 10: stop
    (-34.878, 2.0, (1.8843, 20.4)),
    (24.711, 1.96, None),
    (75.789, 4.29, (1.73608, 42.4)),
    (-25.811, 0.43, None),
    (23.458, 4.37, (1.73608, 42.4)),  # 15
    (-391.973, 12.27, None),
    (INF, 1.0, (1.45175, 23.6)),
    (INF, 2.5, None),
    (INF, 0.5, (1.45175, 23.6)),
    (INF, 1.98, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480762B2/table-4")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
