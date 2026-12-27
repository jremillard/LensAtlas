"""US12693501B2/embodiment-3: miniature camera lens, 9 elements, 7.615 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 7.615 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.529, 0.348, (1.5343, 55.656)),  # 1
    (4.143, 0.085, None),
    (4.178, 0.486, (1.5343, 55.656)),
    (5.274, 0.424, None),
    (INF, -0.158, None),  # 5: stop
    (4.063, 0.919, (1.5343, 55.656)),
    (-26.381, 0.079, None),
    (7.149, 0.348, (1.68061, 18.453)),
    (4.037, 0.861, None),
    (52.82, 0.368, (1.5343, 55.656)),  # 10
    (-18.587, 0.146, None),
    (-14.483, 0.392, (1.68061, 18.453)),
    (-25.428, 0.405, None),
    (-11.702, 0.45, (1.5343, 55.656)),
    (45.773, 0.101, None),  # 15
    (3.463, 0.885, (1.5843, 28.227)),
    (7.837, 1.06, None),
    (6.621, 0.893, (1.5343, 55.656)),
    (2.502, 0.5, None),
    (INF, 0.21, (1.5168, 64.198)),  # 20
    (INF, 0.698, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-3.84037338, -4.04189e-03, -7.0798e-04, -1.79986e-03, 2.079053e-03, -1.15324e-03, 3.66878e-04, -6.73e-05, 6.65e-06, -2.76e-07),
    2: (-22.053192, 2.7449722e-02, -2.90456e-02, 1.031361e-02, 1.942281e-03, -3.65768e-03, 1.640285e-03, -3.7032e-04, 4.3e-05, -2.05e-06),
    3: (-4.79282863, 1.375276e-03, -1.063159e-02, -5.7867e-04, 7.447198e-03, -5.82187e-03, 2.24488e-03, -4.8238e-04, 5.52e-05, -2.63e-06),
    4: (-28.0957137, 1.2966546e-02, -1.441963e-02, 3.106589e-03, 3.248378e-03, -3.36351e-03, 1.467758e-03, -3.5e-04, 4.45e-05, -2.36e-06),
    6: (-17.9329346, 3.2079812e-02, -1.638846e-02, 4.643015e-03, 1.697688e-03, -2.50337e-03, 1.212475e-03, -3.095e-04, 4.13e-05, -2.27e-06),
    7: (0.0, 6.176773e-03, -7.137e-03, 4.096941e-03, -8.6847e-04, -6.1425e-04, 5.42136e-04, -1.7901e-04, 2.81e-05, -1.74e-06),
    8: (0.0, -1.248608e-02, -4.18107e-03, 7.80412e-03, -6.06703e-03, 3.029595e-03, -9.7012e-04, 1.9184e-04, -2.14e-05, 1.04e-06),
    9: (-7.08632658, -3.72859e-03, 3.50981e-03, -2.9762e-03, 3.239139e-03, -2.23261e-03, 9.36559e-04, -2.3219e-04, 3.13e-05, -1.76e-06),
    10: (0.0, -1.831639e-02, 1.7992967e-02, -1.378606e-02, 5.979581e-03, -1.45664e-03, 1.69e-04, 1.21e-06, -2.28e-06, 1.55e-07),
    11: (0.0, -2.936705e-02, 4.2858328e-02, -3.153932e-02, 1.2690771e-02, -2.90919e-03, 3.55663e-04, -1.4e-05, -1.32e-06, 1.16e-07),
    12: (0.0, -2.5544e-03, 1.0239141e-02, -7.21586e-03, 1.954908e-03, -3.23e-05, -1.0342e-04, 2.5e-05, -2.52e-06, 9.76e-08),
    13: (0.0, 1.2e-02, -2.172914e-02, 1.4821615e-02, -6.14483e-03, 1.641367e-03, -2.8152e-04, 3e-05, -1.82e-06, 4.82e-08),
    14: (9.712201242, 1.697292e-02, -3.125718e-02, 1.9503649e-02, -6.73996e-03, 1.390118e-03, -1.7247e-04, 1.25e-05, -4.78e-07, 7.26e-09),
    15: (0.0, -5.377039e-02, 2.0010632e-02, -5.19171e-03, 1.020128e-03, -1.8816e-04, 3.02e-05, -3.16e-06, 1.78e-07, -4.08e-09),
    16: (-11.491129, -2.609134e-02, 1.6559213e-02, -7.02728e-03, 1.82e-03, -3.19e-04, 3.83e-05, -3e-06, 1.38e-07, -2.77e-09),
    17: (-4.7133103, -3.90099e-03, 7.35229e-04, -5.375e-04, 1.03543e-04, -9.75e-06, 4.15e-07, 1.65e-09, -7.71e-10, 1.91e-11),
    18: (-3.88291073, -5.274189e-02, 9.982039e-03, -1.86233e-03, 2.66239e-04, -2.4e-05, 1.33e-06, -4.4e-08, 8.08e-10, -6.34e-12),
    19: (-5.93718329, -2.064871e-02, 3.51225e-03, -5.0318e-04, 4.98e-05, -3.23e-06, 1.35e-07, -3.54e-09, 5.3e-11, -3.46e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12693501B2/embodiment-3")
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
# From surface 19, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[18:-1])
print(json.dumps(out))
