"""US11169363B2/example-4: miniature camera lens, 7 elements, 4.25 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.25 / 1.47
HALF_FIELD = 39.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7322, 0.24, (1.65, 21.54)),  # 1
    (1.4248, 0.385, None),
    (INF, -0.35, None),  # 3: stop
    (1.7448, 0.8601, (1.544, 55.57)),
    (49.1586, 0.0552, None),  # 5
    (6.7059, 0.24, (1.671, 19.24)),
    (4.2849, 0.26, None),
    (INF, 0.3115, None),
    (5.6525, 0.24, (1.671, 19.24)),
    (5.8321, 0.2276, None),  # 10
    (-2.57, 0.4406, (1.544, 55.57)),
    (-1.7007, 0.0249, None),
    (3.0495, 0.3698, (1.65, 21.54)),
    (3.4639, 0.6418, None),
    (13.0684, 0.3516, (1.544, 55.57)),  # 15
    (1.9392, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.169617, -2.920082e-02, -2.646636e-02, 2.955716e-02, -2.854058e-02, 1.124635e-02, -1.502903e-03, 0.0),
    2: (-1.440092, -5.065954e-02, -4.463808e-02, 6.550671e-02, -5.416895e-02, 2.031825e-02, -2.758358e-03, 0.0),
    4: (-0.5343969, -2.313812e-02, -3.22784e-02, 5.723221e-02, -2.798194e-02, 5.02913e-03, 0.0, 0.0),
    5: (-90.0, -1.464731e-01, 1.874526e-01, -1.17758e-01, 4.221809e-02, -7.533961e-03, 4.580688e-04, 0.0),
    6: (-90.0, -1.734249e-01, 2.740077e-01, -1.790364e-01, 3.770935e-02, 1.34865e-02, -5.546684e-03, 0.0),
    7: (-68.40627, 2.010622e-02, 4.681424e-03, 7.684808e-02, -9.807015e-02, 5.062676e-02, -6.214777e-03, 0.0),
    9: (-4.10993, -1.517067e-01, 1.229672e-01, -2.247065e-01, 1.849384e-01, -7.75744e-02, 6.126011e-03, 4.608985e-03),
    10: (-1.032978, -1.267171e-01, 6.317504e-02, -6.360875e-02, -4.444152e-03, 3.392456e-02, -1.857417e-02, 3.331079e-03),
    11: (-13.08324, -8.026625e-02, 7.833934e-02, -8.295078e-02, 4.494801e-02, -8.94011e-03, 0.0, 0.0),
    12: (-1.033795, -1.049964e-01, 2.19135e-01, -3.425971e-01, 3.050936e-01, -1.518859e-01, 4.031415e-02, -4.421961e-03),
    13: (-34.30436, 3.026791e-02, -9.540884e-02, 6.819605e-02, -2.673413e-02, 4.477604e-03, -1.84641e-04, -6.135129e-06),
    14: (-22.40225, 1.287661e-02, -7.473049e-02, 5.769516e-02, -2.4777e-02, 5.724534e-03, -6.630462e-04, 3.057115e-05),
    15: (15.41335, -2.488695e-01, 1.024526e-01, -3.24035e-02, 8.8401e-03, -1.587101e-03, 1.549099e-04, -6.291312e-06),
    16: (-7.65355, -1.424096e-01, 6.78342e-02, -2.29828e-02, 5.106979e-03, -6.832286e-04, 4.895172e-05, -1.429839e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11169363B2/example-4")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
