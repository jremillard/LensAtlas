"""US9678312B2/example-2: wide-angle lens, 7 elements, 3.4 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.4 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.8051, 0.89, (1.7725, 49.6)),  # 1
    (3.6466, 2.8, None),
    (20.1911, 1.88, (1.95906, 17.47)),
    (-20.1911, 0.59, None),
    (70.2852, 2.54, (1.755, 52.32)),  # 5
    (-7.4778, -0.065, None),
    (INF, 0.4, None),  # 7: stop
    (-6.6628, 0.8, (1.95906, 17.47)),
    (17.9478, 0.615, None),
    (-130.3315, 2.9, (1.8061, 40.93)),  # 10
    (-5.6039, 0.38, None),
    (5.8416, 3.4, (1.618, 63.33)),
    (-15.5255, 1.8, None),
    (-5.4343, 1.04, (1.95906, 17.47)),
    (-15.0563, 1.132, None),  # 15
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.3001, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 2.7342406e-03, -7.0495812e-03, 6.5596899e-03, -4.9972386e-03, 1.9475025e-03, -4.1777476e-04, 2.3569638e-04, -1.6651449e-04, 3.5311677e-05),
    11: (0.0, 1.4219633e-03, -1.962186e-03, 1.1927854e-03, -6.5437782e-04, 1.556015e-04, 1.3219287e-05, -1.0691312e-05, -1.3601172e-06, 5.291666e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678312B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
