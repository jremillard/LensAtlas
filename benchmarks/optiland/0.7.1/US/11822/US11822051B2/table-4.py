"""US11822051B2/table-4: camera lens, 7 elements, 14 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 14 / 3
HALF_FIELD = 16.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 3.2, (1.6349, 23.9)),  # 1
    (INF, 3.2, (1.6349, 23.9)),
    (INF, 2.0, None),
    (13.85474, 1.896, (1.6714, 19.2)),
    (60.07426, 1.4, None),  # 5
    (34.36276, 0.954, (1.5676, 37.3)),
    (4.38641, 0.0, None),
    (INF, 4.96087, None),  # 8: stop
    (5.1806, 2.0, (1.5441, 56)),
    (-15.63158, 0.5556, None),  # 10
    (-66.15421, 0.7228, (1.615, 25.9)),
    (5.73575, 0.15, None),
    (5.96723, 1.2, (1.5441, 56)),
    (-36.14445, 4.1752, None),
    (-17.61801, 3.38, (1.6714, 19.2)),  # 15
    (-8.00066, 0.6, None),
    (-12.72177, 1.2, (1.5441, 56)),
    (9.79121, 3.0, None),
    (INF, 0.21, (1.5167, 64.1)),
    (INF, 0.6555, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-16.14177782, 1.762085e-03, -3.32e-05, -1.67e-05, 6.12e-06, -1.23e-06, 1.51e-07, -1.13e-08, 4.74e-10, -8.4e-12),
    5: (-99.0, 1.967089e-03, -6.93e-05, -7.46e-05, 3.83e-05, -1.09e-05, 1.88e-06, -1.95e-07, 1.11e-08, -2.7e-10),
    6: (0.0, -7.277943e-03, 2.14376e-04, 1.7835e-04, -8.46e-05, 2.16e-05, -3.38e-06, 3.23e-07, -1.71e-08, 3.83e-10),
    7: (0.0, -1.1327878e-02, 5.78359e-04, 2.47897e-04, -1.61e-04, 5.15e-05, -1.01e-05, 1.22e-06, -8.3e-08, 2.43e-09),
    9: (0.0, -5.40313e-04, 1.71393e-04, -3.43e-05, 4.08e-06, -9.24e-07, 2.8e-07, -3.93e-08, 2.45e-09, -5.68e-11),
    10: (0.0, -2.665773e-03, 3.318416e-03, -1.346635e-03, 2.87e-04, -3.45e-05, 2.56e-06, -1.42e-07, 6.64e-09, -1.71e-10),
    11: (0.0, -1.4006023e-02, 1.3749257e-02, -6.988073e-03, 2.040855e-03, -3.66956e-04, 4.26e-05, -3.24e-06, 1.53e-07, -3.44e-09),
    12: (0.0, -2.9127707e-02, 3.2145691e-02, -1.7844204e-02, 5.533008e-03, -1.014555e-03, 1.13559e-04, -7.8e-06, 3.15e-07, -6.03e-09),
    13: (0.0, -1.6797476e-02, 2.2894938e-02, -1.2778763e-02, 3.932575e-03, -7.11386e-04, 7.76e-05, -5.01e-06, 1.78e-07, -2.76e-09),
    14: (0.0, 3.706174e-03, 8.82219e-04, -7.13129e-04, 3.70418e-04, -1.29539e-04, 2.91e-05, -3.95e-06, 2.93e-07, -9.19e-09),
    15: (0.0, 1.735256e-03, -3.26231e-04, 1.88563e-04, -1.00624e-04, 2.84e-05, -5.01e-06, 5.47e-07, -3.46e-08, 9.62e-10),
    16: (0.0, -3.688312e-03, 1.530866e-03, -1.1221e-04, -4.51e-05, 1.12e-05, -1.08e-06, 5.03e-08, -9.9e-10, 3.97e-12),
    17: (0.0, -2.2332799e-02, 5.513251e-03, -4.72961e-04, -1.1116e-04, 3.68e-05, -4.56e-06, 3.03e-07, -1.1e-08, 1.78e-10),
    18: (0.0, -1.7010848e-02, 4.618559e-03, -1.142766e-03, 2.5807e-04, -4.92e-05, 6.91e-06, -6.31e-07, 3.27e-08, -7.32e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11822051B2/table-4")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 18, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[17:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
