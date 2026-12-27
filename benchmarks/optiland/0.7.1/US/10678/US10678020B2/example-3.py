"""US10678020B2/example-3: miniature camera lens, 6 elements, 4.95 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7482, 0.8942, (1.544, 55.86)),  # 1
    (-4.5726, 0.04, None),
    (132.2669, 0.207, (1.661, 20.37)),  # 3: stop
    (3.6, 0.2, None),
    (18.1383, 0.3642, (1.535, 55.66)),  # 5
    (18.0502, 0.7476, None),
    (-2.998, 0.213, (1.544, 55.86)),
    (-39.1973, 0.3124, None),
    (13.8817, 0.3539, (1.661, 20.37)),
    (-10.5054, 0.07, None),  # 10
    (-5.132, 0.5021, (1.535, 55.66)),
    (10.483, 0.0101, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.8137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.65817, 2.62123e-02, -1.860909e-03, -9.541409e-03, 1.429125e-02, -1.151462e-02, 5.12161e-03, -9.209958e-04),
    2: (-10.46659, 1.270284e-02, 1.488725e-01, -3.05583e-01, 3.304381e-01, -2.057247e-01, 6.893918e-02, -9.304175e-03),
    3: (0.0, 1.195607e-02, 2.272704e-01, -2.410696e-01, -1.082214e-01, 4.451042e-01, -3.833937e-01, 1.199775e-01),
    4: (-2.358967, 6.743211e-02, 1.453684e-01, 1.829561e-01, -9.230553e-01, 1.340656e+00, -1.069235e+00, 4.166469e-01),
    5: (0.0, 1.214149e-01, 7.793503e-02, -5.909296e-04, -1.504283e-01, 7.64741e-02, 0.0, 0.0),
    6: (0.0, -8.820284e-04, 2.400965e-02, -9.379072e-02, 3.142787e-02, -3.799053e-02, 0.0, 0.0),
    7: (9.673547, -2.502225e-01, 4.990274e-01, -1.924435e-01, -3.549282e-01, 1.436517e-01, 0.0, 0.0),
    8: (98.99756, -3.163239e-01, 5.705373e-01, -3.488634e-02, -4.123792e-01, 2.004521e-01, 0.0, 0.0),
    9: (0.0, -1.530626e-01, -2.999588e-01, 7.921745e-01, -9.765142e-01, 6.146528e-01, -1.506038e-01, 0.0),
    10: (71.37419, -5.853174e-02, -2.994899e-01, 5.170956e-01, -4.199935e-01, 1.756842e-01, -2.698906e-02, 0.0),
    11: (8.042867, -1.911985e-01, 1.308913e-01, 4.024057e-02, -5.110691e-02, 1.033988e-02, 0.0, 0.0),
    12: (0.4566465, -2.01796e-01, 1.666859e-01, -1.025963e-01, 3.504971e-02, -5.775045e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678020B2/example-3")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
