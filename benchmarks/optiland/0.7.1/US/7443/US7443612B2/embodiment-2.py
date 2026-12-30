"""Camera lens, 7 elements, 24.08 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    6: (-1.0867781, -7.2102825e-05, -0.0001274573, -0.00017996678, 3.897292e-05, -6.0963747e-06, 3.6036021e-07, 2.4760919e-08, -2.998961e-09, 1.5955927e-10, 6.5081821e-12, 7.7625823e-14, -1.5549864e-14, -3.0010563e-15, -2.845268e-16, -2.383789e-17, -1.7594329e-18, -8.811165e-20, 5.4746412e-21),
    7: (-1.1761413, 5.9970773e-05, -8.3128491e-05, 3.2361594e-05, -3.0872271e-05, 6.4823636e-06, -4.5025273e-07, -7.2990527e-09, 3.7397412e-09, 4.0519913e-11, -1.6685105e-12, -8.1520316e-13, -3.2369916e-14, -1.762455e-15, -2.9452853e-16, -2.7537973e-17, -8.6692271e-19, -1.5697868e-20, 6.1339085e-21),
    10: (-1.7463096, 0.0013965068, -0.0010269541, 0.00013973523, -8.7167744e-06, -1.9469196e-06, 5.6424014e-07, -5.8539934e-08, 2.9001334e-09, -9.8223455e-11, -2.153734e-12, 1.1070132e-13, 3.3987027e-14, 3.2895031e-15, 2.8251477e-16, -1.3606491e-18, 7.7955027e-19, -2.7468082e-19, -2.4315024e-20),
    11: (0.1897726, 0.0031824487, -0.0017966044, 0.00032616692, -3.9207206e-05, 2.8183783e-06, -2.4860883e-07, 3.24078342e-08, -2.1304301e-09, 4.4223254e-11, -1.7609585e-12, -1.8780084e-13, 2.2572632e-15, -2.4738071e-16, 1.6679031e-16, 4.9854376e-17, -3.6054477e-18, -1.4060856e-19, 9.1141513e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22.28, 0.9, 1.834),  # 1
    (-261.77, 0.1, None),
    (11.83, 4.35, 1.835),
    (-19.29, 1.3, 1.76182),
    (145.72, 1.96, None),  # 5
    (25.52, 1.3, 1.68893),
    (20.02, 1.99, None),
    (-45.2, 4.0, 1.58913),
    (-10.58, 2.05, None),
    (-65.56, 2.8, 1.49023),  # 10
    (-211.15, 1.41, None),
    (-13.78, 1.0, 1.5168),
    (94.97, 7.87422, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7443612B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
