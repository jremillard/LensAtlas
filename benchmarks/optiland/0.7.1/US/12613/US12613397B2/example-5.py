"""US12613397B2/example-5: camera lens, 14 elements, 56.57 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.57 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (619.6962, 1.7, (1.51742, 52.15)),  # 1
    (53.001, 6.4799, None),
    (63.699, 3.0525, (1.8485, 43.79)),
    (97.7288, 13.68, None),
    (47.2761, 4.3853, (2.00069, 25.46)),  # 5
    (207.9748, 0.4957, None),
    (45.5476, 4.8536, (1.55032, 75.5)),
    (1358.1542, 1.3, (1.80518, 25.46)),
    (42.3094, 5.1951, None),
    (INF, 7.9175, None),  # 10: stop
    (-65.6244, 3.0342, (1.67686, 54.8)),
    (-34.3731, 0.7793, None),
    (-37.2705, 1.3, (1.5927, 35.45)),
    (20.8727, 12.336, (1.55032, 75.5)),
    (-24.2821, 0.6247, None),  # 15
    (-23.4861, 1.22, (1.77047, 29.74)),
    (47.3162, 7.4334, (1.902, 25.26)),
    (-36.8872, 1.83, None),
    (64.3302, 8.4883, (1.8707, 40.73)),
    (-49.9352, 1.42, (1.5927, 35.45)),  # 20
    (43.2942, 5.8023, None),
    (-91.9029, 1.3, (1.48749, 70.44)),
    (-1098.1976, 4.1309, None),
    (-156.0822, 2.858, (1.68948, 31.02)),
    (INF, 17.4417, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0907, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, -1.4684544e-05, 1.4193437e-08, -9.9616058e-10, 1.8421719e-11, -2.19339e-13, 1.6266855e-15, -7.3958895e-18, 1.8774417e-20, -2.0582374e-23),
    12: (0.0, -6.8380996e-06, 1.4704274e-08, -7.9138466e-10, 1.3306035e-11, -1.4369797e-13, 9.6817276e-16, -4.0354185e-18, 9.4770742e-21, -9.7205315e-24),
    24: (0.0, -3.9688167e-05, 1.0499302e-07, -7.891738e-10, 4.8224519e-12, -1.8169691e-14, 3.9210226e-17, -3.7131076e-20, -6.6484212e-24, 2.6860442e-26),
    25: (0.0, -3.4632069e-05, 8.6720325e-08, -3.97372e-10, 1.4871086e-12, -1.5553129e-15, -1.024821e-17, 4.593719e-20, -7.5481412e-23, 4.5910618e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-5")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
