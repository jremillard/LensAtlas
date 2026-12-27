"""US9615008B2/example-4: wide-angle lens, 8 elements, 3.51 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.51 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.2922, 1.2, (1.788, 47.37)),  # 1
    (3.3941, 1.05, None),
    (3.3009, 0.8, (1.7703, 47.4)),
    (2.103, 1.93, None),
    (-29.1194, 1.86, (1.92286, 18.9)),  # 5
    (-10.4715, 0.16, None),
    (5.9243, 0.8, (1.92286, 18.9)),
    (3.8686, 0.85, None),
    (6.3288, 2.2, (1.62041, 60.29)),
    (-4.8444, 1.65, None),  # 10
    (INF, 0.7, None),  # 11: stop
    (-53.1201, 1.3, (1.691, 54.82)),
    (-4.8861, 0.5, None),
    (-3.4, 0.8, (1.95906, 17.47)),
    (-6.1346, 0.1, None),  # 15
    (47.5527, 1.2, (1.72916, 54.68)),
    (-18.1777, 0.5, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 3.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.86587267, 2.4299088e-03, -5.8217083e-04, 5.8152821e-06, 6.2822673e-07),
    4: (-1.75612206, 1.9345987e-02, -1.5833305e-03, -3.4080973e-05, 7.5602547e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9615008B2/example-4")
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
