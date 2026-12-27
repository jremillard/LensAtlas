"""US9904040B2/example-5: telephoto lens, 11 elements, 87.284 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 87.284 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (256.04217, 3.0, (1.51742, 52.43)),  # 1
    (-416.45669, 1.22, None),
    (56.55825, 7.0, (1.497, 81.54)),
    (-246.42222, 0.1, None),
    (49.87626, 6.81, (1.603, 65.44)),  # 5
    (-117.49447, 4.0, (1.834, 37.16)),
    (63.73847, 8.0, None),
    (INF, 5.0, None),  # 8: stop
    (-95.63732, 3.01, (2.00272, 19.32)),
    (-67.1906, 1.65, (1.53775, 74.7)),  # 10
    (36.59838, 17.0, None),
    (-98.28826, 2.75, (1.55332, 71.68)),
    (-75.0, 3.0, None),
    (89.66312, 8.01, (1.6968, 55.53)),
    (-33.71288, 1.41, (1.59551, 39.24)),  # 15
    (26.05104, 8.5, (1.755, 52.32)),
    (-84.47282, 4.258, None),
    (-27.4998, 2.0, (1.51633, 64.14)),
    (-77.73467, 26.039, None),
    (INF, 2.85, (1.51633, 64.14)),  # 20
    (INF, 2.0074, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (0.0, -1.1422608e-05, 9.7469924e-06, 2.4521799e-07, 1.3221296e-09, -8.6693458e-10, -1.0747008e-10, -7.8994198e-12, -3.631976e-13, -5.9314083e-15, 1.1758217e-15, 1.4712149e-16, 1.0835327e-17, 2.617446e-19, -2.6169408e-20, -4.8675474e-21, -4.2571379e-22, -1.1512165e-23, 2.6949871e-24),
    13: (0.0, -1.1351787e-05, 3.9502577e-06, 3.4171182e-07, -6.0449277e-09, -1.6641184e-09, -1.0934156e-10, -3.762068e-12, 1.914771e-15, 5.0499868e-15, 3.7424058e-16, 3.7242945e-18, -2.0585811e-18, -2.9476744e-19, -1.1098269e-20, 5.0994173e-22, 9.2017809e-23, 3.646474e-24, -4.1095806e-25),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9904040B2/example-5")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
