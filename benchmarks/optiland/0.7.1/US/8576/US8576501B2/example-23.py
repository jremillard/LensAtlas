"""US8576501B2/example-23: miniature camera lens, 5 elements, 1.041 mm, f/2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.041 / 2.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.907, 0.9, (1.83481, 42.72)),  # 1
    (2.97, 2.09, None),
    (-5.962, 0.8, (1.53048, 55.72)),
    (1.227, 0.532, None),
    (1.718, 1.512, (1.632, 23.41)),  # 5
    (-23.53, 0.563, None),
    (INF, 0.185, None),  # 7: stop
    (2.259, 1.235, (1.53048, 55.72)),
    (-1.146, 0.104, None),
    (-1.177, 0.835, (1.632, 23.41)),  # 10
    (-1.734, 1.405, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-6.436, -9.573e-03, 1.6361e-04, 1.7225e-05, 1.6924e-06, 1.4303e-07),
    4: (-0.68153, -2.1902e-03, 6.0297e-05, 1.6131e-05, 2.1546e-06, 0.0),
    5: (0.0, 2.1181e-03, -1.0224e-04, -2.5155e-05, -3.9136e-06, 0.0),
    6: (-2.1265, 1.4057e-01, -9.1253e-02, 2.4765e-02, -1.9462e-03, -1.1036e-04),
    7: (0.0, -1.2067e-02, 3.191e-03, -3.8091e-03, 2.0015e-03, -3.2495e-04),
    8: (0.0, 1.8176e-02, -1.1139e-02, 2.3137e-02, -1.4515e-02, 2.8361e-03),
    9: (-2.0, -2.3805e-01, 3.0744e-01, -2.4977e-01, 1.294e-02, 0.0),
    10: (0.0, -9.0214e-02, 2.0175e-01, -2.1783e-01, 1.0648e-01, -1.7154e-02),
    11: (-2.0, -3.5627e-03, -4.5454e-02, 4.0068e-02, -1.0784e-02, 1.1365e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8576501B2/example-23")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
