"""US10788653B2/example-7: telephoto lens, 10 elements, 48.509 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 48.509 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (34.19932, 5.289, (1.71833, 32.38)),  # 1
    (-1096.63098, 0.2, None),
    (20.75365, 3.808, (1.59522, 67.73)),
    (34.84796, 1.078, (1.51999, 64.23)),
    (11.96163, 5.094, None),  # 5
    (INF, 5.861, None),  # 6: stop
    (-13.46203, 3.719, (1.77171, 27.93)),
    (51.61499, 6.01, (1.59522, 67.73)),
    (-17.97847, 3.024, None),
    (25135.4067, 6.0, (1.80618, 47.38)),  # 10
    (-32.0255, 0.2, None),
    (30.89268, 2.853, (1.74995, 53.01)),
    (325.22326, 2.407, None),
    (78.6969, 1.0, (1.98929, 23.17)),
    (15.24617, 4.344, None),  # 15
    (54.18708, 6.0, (2.00001, 15)),
    (-335.09932, 8.722, None),
    (-22.57582, 6.0, (1.80853, 36.27)),
    (-18.306, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),  # 20
    (INF, 7.743, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10788653B2/example-7")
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
