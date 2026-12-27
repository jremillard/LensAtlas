"""US10698182B2/example-7: wide-angle lens, 10 elements, 16.764 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.764 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.74586, 1.2, (1.72986, 57.66)),  # 1
    (11.49413, 4.78, None),
    (90.70235, 1.8, (1.5168, 64.2)),
    (85.26901, 3.1, None),
    (-250.05626, 1.51, (1.62581, 32.94)),  # 5
    (12.73259, 4.0, (1.883, 39.22)),
    (-39.30293, 4.1, None),
    (INF, 5.4, None),  # 8: stop
    (-21.43119, 3.3, (1.84887, 40.12)),
    (-22.12012, 0.2, None),  # 10
    (INF, 5.812, (1.74341, 53.66)),
    (-9.49327, 0.78, (1.63835, 34.4)),
    (82.54151, 3.82, (1.83481, 42.74)),
    (-17.90546, 2.0, None),
    (-42.43015, 0.54, (1.69895, 30.13)),  # 15
    (24.5534, 5.0, None),
    (397.0123, 4.628, (1.5168, 64.2)),
    (-28.73855, 11.009, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.003, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 9.4314232e-04, -1.0866734e-03, 5.8286992e-04, -1.3844323e-04, 4.781138e-07, 6.4585381e-06, -9.1052661e-07, -9.243212e-08, 2.8893888e-08, -3.1502665e-10, -3.8181914e-10, 1.9908161e-11, 2.318486e-12, -1.7669813e-13, -5.2199826e-15, 4.9830984e-16, 0.0, 0.0),
    4: (0.0, -4.7418193e-19, -2.608351e-04, 2.3732681e-04, -7.8096152e-05, 4.6630734e-06, 3.3973858e-06, -6.934343e-07, -3.390617e-08, 2.047111e-08, -7.3622776e-10, -2.6781455e-10, 2.0003916e-11, 1.5809712e-12, -1.6319822e-13, -3.1563694e-15, 4.3785858e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 3.7192302e-05, -5.8673701e-05, 3.4826099e-05, -3.6453196e-06, -2.6327059e-06, 6.6716658e-07, 1.0734243e-07, -4.8492306e-08, -9.4753935e-10, 1.897733e-09, -9.0219305e-11, -3.9883829e-11, 2.5205905e-12, 4.9232261e-13, 5.3923941e-14, -2.5590872e-14, 1.7491022e-15),
    10: (0.0, 3.5069803e-04, -9.7348675e-05, 9.9865623e-06, 3.9555831e-05, -1.0116189e-05, -2.6086249e-06, 1.2382931e-06, 5.5635157e-08, -7.5779769e-08, 2.8068296e-09, 2.6351799e-09, -2.1020853e-10, -5.3032672e-11, 5.6155232e-12, 5.6465242e-13, -6.8541145e-14, -2.6186903e-15, 3.357185e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698182B2/example-7")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
