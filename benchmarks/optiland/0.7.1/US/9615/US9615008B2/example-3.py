"""US9615008B2/example-3: wide-angle lens, 8 elements, 3.5 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.5 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.518, 0.8, (1.7725, 49.6)),  # 1
    (3.199, 1.2, None),
    (3.5051, 0.8, (1.8061, 40.88)),
    (2.3364, 1.8, None),
    (-28.7076, 1.76, (1.95906, 17.47)),  # 5
    (-10.8755, 0.1, None),
    (5.618, 0.8, (1.95906, 17.47)),
    (3.7971, 0.9, None),
    (6.1128, 2.2, (1.618, 63.33)),
    (-4.8719, 1.51, None),  # 10
    (INF, 1.1, None),  # 11: stop
    (-38.9068, 1.3, (1.6968, 55.53)),
    (-5.8158, 0.71, None),
    (-3.4, 0.8, (1.95906, 17.47)),
    (-6.7284, 0.1, None),  # 15
    (24.538, 1.2, (1.7725, 49.6)),
    (-11.7677, 0.5, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 2.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.983412366, 2.3342799e-03, -3.4412273e-04, 1.0593991e-05, -3.9173272e-07),
    4: (-1.34470487, 1.0344955e-02, -6.5960619e-04, 4.0737099e-06, -2.6196174e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9615008B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
