"""US9019634B2/example-6: camera lens, 6 elements, 0.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.1382, 1.23319, (1.8348, 42.7)),  # 1
    (4.1198, 2.14134, None),
    (4.9385, 1.00001, (1.5339, 55.9)),
    (0.9023, 1.8572, None),
    (-14.5206, 1.50018, (1.614, 25.5)),  # 5
    (-4.4649, 0.93804, None),
    (INF, 0.20001, None),  # 7: stop
    (4.0011, 1.5002, (1.755, 52.3)),
    (-3.2146, 0.40407, None),
    (-2.6843, 0.60196, (1.9229, 18.9)),  # 10
    (55.2372, 0.10004, None),
    (3.3034, 1.56644, (1.5339, 55.9)),
    (-2.0245, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.20833, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 3.5767133e-02, 4.7573447e-03, -1.388839e-03, -2.1075877e-03, -7.2502444e-04, 2.7290721e-04),
    4: (-1.0, 8.9794224e-03, 5.7195254e-02, 1.0851729e-02, 3.2638339e-03, -4.7171889e-03, -6.9315691e-03),
    5: (-1.0, 9.2741708e-03, -7.0175313e-03, -2.5264498e-04, 3.1650013e-03, 1.6740932e-03, -1.5873107e-03),
    6: (-1.0, -6.6050291e-03, 4.9265978e-03, -6.2555321e-04, -2.1398532e-03, -1.2823966e-04, 1.1571347e-03),
    12: (-1.0, 5.7360652e-03, -1.516684e-03, -2.629928e-04, 8.6551905e-04, 4.5739198e-04, -3.5735299e-04),
    13: (-1.0, 3.0949784e-02, 2.482873e-02, 6.2369612e-03, 6.2999431e-05, -1.3182863e-03, -2.8928602e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9019634B2/example-6")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
