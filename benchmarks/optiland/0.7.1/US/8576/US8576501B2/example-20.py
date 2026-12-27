"""US8576501B2/example-20: miniature camera lens, 6 elements, 0.96 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 0.96 / 2.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.656, 0.9, (1.83481, 42.72)),  # 1
    (2.952, 2.056, None),
    (-10.397, 0.8, (1.53048, 55.72)),
    (1.182, 0.435, None),
    (1.808, 1.498, (1.632, 23.41)),  # 5
    (-4.493, 0.222, None),
    (-3.735, 0.8, (1.53048, 55.72)),
    (-3.285, 0.0, None),
    (INF, 0.195, None),  # 9: stop
    (135.095, 1.195, (1.53048, 55.72)),  # 10
    (-0.806, 0.1, None),
    (-1.05, 0.8, (1.632, 23.41)),
    (-1.688, 1.4, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.4, 2.1197e-02, -8.1048e-03, 1.1911e-03, -6.1743e-05),
    4: (-1.0075, 1.027e-01, -6.6789e-02, 7.4458e-03, 1.4415e-03),
    5: (0.0, 1.7489e-02, -1.033e-02, 4.0519e-03, 0.0),
    6: (0.0, 6.7744e-02, 1.991e-02, 1.3107e-02, 0.0),
    7: (0.0, 1.1942e-01, -2.2076e-03, 2.0294e-02, 1.8559e-02),
    8: (0.0, 2.651e-01, -1.3237e-01, 1.4367e+00, -2.4886e+00),
    10: (0.0, 1.7803e-01, -1.2722e-01, 2.6231e-01, -3.1844e-01),
    11: (-2.0, -2.517e-01, 2.5052e-01, -1.2915e-02, -1.4578e-01),
    12: (0.0, -1.6735e-01, 6.1925e-01, -2.985e-01, 4.224e-02),
    13: (0.0, -8.5301e-02, 1.0428e-01, -2.3519e-03, -5.1011e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8576501B2/example-20")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
