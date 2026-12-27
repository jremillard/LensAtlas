"""US10690893B2/example-4: camera lens, 6 elements, 8.384 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 8.384 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.9235, 2.0, (1.84999, 43)),  # 1
    (5.53636, 3.211, None),
    (-229.19617, 4.0, (1.68117, 34.06)),
    (9.90439, 1.082, None),
    (31.73499, 8.443, (1.53726, 56.41)),  # 5
    (-8.49124, 3.101, None),
    (INF, 10.084, None),  # 7: stop
    (376.68267, 6.291, (1.59522, 67.73)),
    (-21.9451, 8.48, None),
    (23.81866, 4.878, (1.62358, 60.25)),  # 10
    (-13.45204, 0.2, None),
    (-12.93746, 1.253, (1.95906, 17.47)),
    (-30.44913, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 5.345, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10690893B2/example-4")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
