"""US9615008B2/example-6: wide-angle lens, 8 elements, 3.53 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 3.53 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.8116, 1.2, (1.6516, 58.55)),  # 1
    (3.6107, 1.2, None),
    (8.9516, 1.09, (1.816, 46.62)),
    (3.1995, 1.6, None),
    (-11.4859, 1.31, (1.92286, 18.9)),  # 5
    (-7.8453, 0.5, None),
    (9.6912, 1.0, (1.92286, 18.9)),
    (5.6069, 0.2, None),
    (4.4446, 2.2, (1.618, 63.33)),
    (-4.8024, 2.07, None),  # 10
    (INF, 1.57, None),  # 11: stop
    (35.659, 1.3, (1.6516, 58.55)),
    (-6.4448, 0.51, None),
    (-3.4901, 0.89, (1.92286, 18.9)),
    (-7.5187, 0.35, None),  # 15
    (8.4389, 1.2, (1.7725, 49.6)),
    (26.3446, 0.5, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 1.53, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.68190007, 2.0245006e-04, -2.5975151e-04, 5.4126102e-05, -6.0807833e-06),
    10: (-1.10259789, -1.1440198e-03, -1.8507498e-05, 5.8756545e-06, -2.2579352e-06),
    16: (-0.09822808, -1.1399164e-05, 8.9973033e-06, -4.6020249e-07, -6.7417324e-08),
    17: (24.628238, 1.5338862e-04, -1.2230657e-05, -2.9515004e-07, -8.7710904e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9615008B2/example-6")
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
