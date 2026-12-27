"""US8654242B2/example-1: miniature camera lens, 5 elements, 5.676 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.676 / 2.8
HALF_FIELD = 31.835

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.198, None),  # 1: stop
    (2.233, 0.719, (1.5447, 56.15)),
    (-10.845, 0.057, None),
    (8.923, 0.309, (1.632, 23.41)),
    (2.541, 1.153, None),  # 5
    (-8.649, 0.989, (1.5447, 56.15)),
    (-2.164, 0.434, None),
    (-1.236, 0.717, (1.5447, 56.15)),
    (-1.208, 0.365, None),
    (-13.767, 0.741, (1.5447, 56.15)),  # 10
    (2.216, 0.545, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.27712, 1.0727e-03, -9.7461e-04, 4.9097e-03, -3.5422e-03, 1.7884e-05, 9.0659e-04, 0.0),
    3: (30.0, 2.8807e-02, 4.4642e-03, -2.4924e-02, 3.666e-02, -2.7454e-02, 9.198e-03, 0.0),
    4: (9.1369, -3.1674e-02, 4.1982e-02, -5.9335e-02, 5.9406e-02, -3.2711e-02, 7.6099e-03, 0.0),
    5: (-3.471, -2.0407e-02, 2.8638e-02, 1.793e-03, -2.9256e-02, 3.9051e-02, -2.1808e-02, 4.4472e-03),
    6: (-30.0, -2.9093e-02, -2.0359e-02, 2.0323e-02, -1.7842e-02, 6.3347e-03, -7.779e-04, 0.0),
    7: (-2.1956, -2.689e-02, 3.6781e-03, -1.2738e-02, 8.5083e-03, -3.1449e-03, 4.4186e-04, 0.0),
    8: (-2.2049, -1.956e-02, 1.065e-02, -4.7651e-04, -9.6018e-04, 1.6999e-04, -7.3347e-06, 0.0),
    9: (-3.1011, -3.9066e-02, 2.1035e-02, -3.2228e-03, 1.9546e-04, -6.9519e-06, 1.439e-06, 0.0),
    10: (10.018, -3.2152e-02, 2.7496e-03, 3.7554e-04, -8.9298e-05, 1.285e-05, -7.8443e-07, 0.0),
    11: (-13.055, -2.0428e-02, 3.3677e-03, -7.8814e-04, 1.1238e-04, -9.0963e-06, 3.1728e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
