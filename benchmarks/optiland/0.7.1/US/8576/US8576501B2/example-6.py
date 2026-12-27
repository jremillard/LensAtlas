"""US8576501B2/example-6: miniature camera lens, 4 elements, 1.122 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.122 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.723, 1.4, (1.883, 40.81)),  # 1
    (4.376, 2.824, None),
    (11.328, 1.0, (1.53048, 55.72)),
    (1.06, 1.144, None),
    (1.997, 1.87, (1.632, 23.41)),  # 5
    (-10.601, 0.479, None),
    (INF, 0.881, None),  # 7: stop
    (3.921, 1.973, (1.53048, 55.72)),
    (-1.761, 1.024, None),
    (INF, 0.5, (1.564, 47)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-29.612, -2.035e-03, -1.6746e-04, 7.2034e-06, 1.3033e-06, -7.3695e-08),
    4: (-3.0, 1.1433e-01, -4.2316e-02, 5.118e-03, 4.1021e-04, -1.0701e-04),
    5: (-1.0, -3.0906e-03, -3.3491e-03, -2.9631e-03, 1.8309e-03, -3.3866e-04),
    6: (-1.0, 1.687e-02, -1.1841e-03, 4.9275e-03, -5.8262e-03, 1.7245e-03),
    8: (-1.0, -3.2047e-02, 2.2974e-02, -1.072e-02, 2.7148e-03, -3.1166e-04),
    9: (1.0, -2.4097e-03, 1.8993e-03, 1.5419e-03, -3.7264e-04, 9.0955e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8576501B2/example-6")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
