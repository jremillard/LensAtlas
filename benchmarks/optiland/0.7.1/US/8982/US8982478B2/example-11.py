"""US8982478B2/example-11: miniature camera lens, 5 elements, 4.15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.169, None),  # 1: stop
    (1.635, 0.737, (1.54488, 54.87)),
    (25.3333, 0.103, None),
    (10.7316, 0.375, (1.63351, 23.63)),
    (2.5832, 0.258, None),  # 5
    (8.9577, 0.374, (1.53391, 55.89)),
    (-37.9403, 0.492, None),
    (-2.8162, 0.366, (1.63351, 23.63)),
    (-4.223, 0.154, None),
    (1.1126, 0.49, (1.53391, 55.89)),  # 10
    (1.0205, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.614, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-22.9582, -1.21022e-02, 8.03312e-01, -8.71179e-01, 1.46552e+00, -1.58221e+01, 6.1729e+01, -1.17946e+02, 1.19215e+02, -5.3504e+01, 2.59856e+00, -1.26636e+01, 3.08077e+01, -1.98841e+01, 4.23934e+00),
    3: (-4929.68, -1.8631e-02, -9.78839e-06, 3.44556e-01, -1.93284e+00, 4.09678e+00, -3.48455e+00, 1.36136e+00, -5.36785e+00, 1.10828e+01, -6.52173e+00, -2.13808e+00, 2.83573e+00, 2.67134e-01, -6.03158e-01),
    4: (-82.6644, 8.17092e-04, -5.57234e-02, -1.19415e-01, 1.85924e+00, -7.50414e+00, 1.437e+01, -1.05043e+01, -3.03402e+00, -6.28415e-01, 2.31469e+01, -2.77638e+01, 9.71e+00, 1.91802e+00, -1.42796e+00),
    5: (-1.401701, 3.63414e-02, -2.21624e-01, 6.01915e-01, -8.61017e-01, 5.58127e-01, 5.34538e-01, -1.02552e+00, 7.47934e-01, -1.8551e+00, 3.04592e+00, -1.63757e+00, -3.17785e-01, 6.84773e-01, -2.38178e-01),
    6: (-113.139, -1.92337e-01, 9.38999e-01, -2.63569e+00, 3.75981e+00, -3.25225e+00, 1.54145e+00, -1.49115e+00, 4.97118e+00, -5.93314e+00, -9.03967e-02, 4.80527e+00, -3.49131e+00, 1.15868e+00, -1.76781e-01),
    7: (-432.066, 1.8305e-02, -1.35588e-01, 8.34067e-01, -1.9916e+00, 1.08626e+00, 6.81015e-01, 6.06394e-01, -2.48523e+00, 9.99613e-01, 7.4914e-01, -4.24346e-01, 7.38232e-02, -1.93287e-01, 1.11829e-01),
    8: (-76.4596, -1.65724e-01, 7.23681e-01, -1.07528e+00, 1.18613e+00, -6.93265e-01, -8.99071e-01, 8.96294e-01, 1.01176e+00, -1.16568e+00, -3.35923e-01, 6.93027e-01, -1.66717e-01, -4.62973e-02, 1.83623e-02),
    9: (-21.8764, -3.5504e-02, -4.59736e-01, 1.66709e+00, 2.19588e-01, -7.70035e+00, 1.44667e+01, -1.40305e+01, 9.87611e+00, -8.9855e+00, 1.06706e+01, -9.53722e+00, 5.18911e+00, -1.538e+00, 1.9073e-01),
    10: (-34.0219, 5.88465e-01, -7.86054e-01, -1.53939e-01, 8.77829e-01, -5.54381e-01, -1.93577e-01, 3.50534e-01, -1.14057e-01, 1.96866e-02, -2.05451e-02, 6.1802e-03, 2.35008e-03, -1.1705e-03, 1.08467e-04),
    11: (-4.51698, 2.4713e-01, -1.39204e+00, 3.47536e+00, -5.43193e+00, 5.00595e+00, -2.42301e+00, 3.0731e-01, 1.43176e-01, 8.79539e-02, -1.39558e-01, 5.2215e-02, -4.83535e-03, -1.24946e-03, 2.34435e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982478B2/example-11")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
