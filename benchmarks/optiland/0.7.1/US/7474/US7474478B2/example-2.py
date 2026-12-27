"""US7474478B2/example-2: miniature camera lens, 4 elements, 4.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.757, 0.95, (1.58913, 61.2)),  # 1: stop
    (-8.678, 0.1, None),
    (5.793, 0.56, (1.583, 30)),
    (1.887, 0.7, None),
    (-10.156, 1.18, (1.5318, 56)),  # 5
    (-1.398, 0.26, None),
    (-123.873, 0.73, (1.5318, 56)),
    (1.681, 0.7, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.62041, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.16469, -2.12081e-02, -1.43118e-02, 1.16377e-02, -1.05943e-02, 0.0),
    2: (-28.5101, 1.31557e-02, -1.33047e-02, 2.34984e-02, -1.36327e-02, 0.0),
    3: (4.2398, -1.49687e-02, -1.06142e-02, 2.9446e-02, -1.38061e-02, 0.0),
    4: (-0.31433, -2.50576e-02, -7.50142e-03, 9.99244e-03, -1.04369e-04, -1.3234e-03),
    5: (-29.9859, 2.22154e-02, 7.40868e-03, -1.19077e-02, 5.843e-03, -1.08504e-03),
    6: (-3.98791, -1.82628e-02, 1.48695e-02, -3.30679e-03, 1.33229e-03, -2.34428e-04),
    7: (0.0, -3.67733e-02, 7.67427e-03, -3.77719e-04, 2.75372e-05, -4.61185e-06),
    8: (-8.82593, -4.44073e-02, 8.69524e-03, -1.43056e-03, 1.20868e-04, -3.33437e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-2")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
