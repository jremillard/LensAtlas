"""US11169363B2/example-1: miniature camera lens, 7 elements, 4.2 mm, f/1.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.2 / 1.67
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.8442, 0.22, (1.65, 21.54)),  # 1
    (1.4456, 0.3443, None),
    (INF, -0.3, None),  # 3: stop
    (1.6917, 0.7293, (1.544, 55.57)),
    (-24.9877, 0.063, None),  # 5
    (7.756, 0.22, (1.671, 19.24)),
    (4.1526, 0.5819, None),
    (6.0081, 0.23, (1.671, 19.24)),
    (5.4895, 0.2533, None),
    (-2.5634, 0.5225, (1.544, 55.57)),  # 10
    (-1.6332, 0.0346, None),
    (3.522, 0.4069, (1.65, 21.54)),
    (3.8138, 0.4734, None),
    (2.9822, 0.3903, (1.544, 55.57)),
    (1.3432, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.512462, -3.769311e-02, -2.687532e-02, 2.861735e-02, -3.444884e-02, 1.695425e-02, -2.772632e-03, 0.0),
    2: (-2.696217, -5.781236e-02, -3.46999e-02, 6.281952e-02, -5.661115e-02, 2.32939e-02, -3.501283e-03, 0.0),
    4: (-2.048987, -3.824467e-02, -6.472494e-03, 6.435331e-02, -3.985514e-02, 8.476109e-03, 0.0, 0.0),
    5: (-4.624037, -1.169641e-01, 1.737533e-01, -1.268222e-01, 4.679487e-02, -3.468526e-03, -1.418987e-03, 0.0),
    6: (-90.0, -1.371452e-01, 2.611253e-01, -1.985411e-01, 4.718071e-02, 2.332792e-02, -1.103517e-02, 0.0),
    7: (-27.92976, -1.524932e-02, 6.655095e-02, 2.683556e-02, -1.124636e-01, 9.130266e-02, -2.214362e-02, 0.0),
    8: (-20.24293, -1.600042e-01, 1.216079e-01, -2.538709e-01, 2.221389e-01, -9.405877e-02, 1.780846e-04, 9.655662e-03),
    9: (-8.770019, -1.376013e-01, 5.708366e-02, -5.833309e-02, -9.782013e-03, 3.75354e-02, -2.204011e-02, 4.736042e-03),
    10: (-7.116551, -9.003371e-02, 9.042171e-02, -9.573837e-02, 4.885178e-02, -8.413861e-03, 0.0, 0.0),
    11: (-0.6824937, -1.176524e-01, 2.414338e-01, -3.581478e-01, 3.111111e-01, -1.506804e-01, 3.907855e-02, -4.194083e-03),
    12: (-44.26343, 6.263895e-02, -1.179772e-01, 7.417268e-02, -2.543072e-02, 3.637693e-03, -9.475647e-05, -7.446268e-06),
    13: (-0.6432015, 3.669087e-03, -8.433131e-02, 6.250146e-02, -2.4777e-02, 5.31758e-03, -5.726322e-04, 2.40795e-05),
    14: (-0.1615848, -2.937693e-01, 1.151246e-01, -3.408168e-02, 8.8401e-03, -1.581898e-03, 1.557089e-04, -6.307818e-06),
    15: (-4.685195, -1.589045e-01, 7.584751e-02, -2.50093e-02, 5.419496e-03, -7.174241e-04, 5.177881e-05, -1.554817e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11169363B2/example-1")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
