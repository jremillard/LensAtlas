"""US11169363B2/example-2: miniature camera lens, 7 elements, 4.09 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.09 / 1.84
HALF_FIELD = 38.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.8914, 0.23, (1.65, 21.54)),  # 1
    (1.472, 0.3341, None),
    (INF, -0.3, None),  # 3: stop
    (1.7078, 0.6441, (1.544, 55.57)),
    (-23.0695, 0.0882, None),  # 5
    (6.4916, 0.23, (1.671, 19.24)),
    (3.8094, 0.5846, None),
    (7.4957, 0.24, (1.671, 19.24)),
    (7.6279, 0.2161, None),
    (-2.4626, 0.5945, (1.544, 55.57)),  # 10
    (-1.6431, 0.0296, None),
    (3.5532, 0.4551, (1.65, 21.54)),
    (3.9304, 0.4717, None),
    (2.8688, 0.389, (1.635, 23.97)),
    (1.4043, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.750671, -3.912995e-02, -2.612766e-02, 2.851548e-02, -3.451114e-02, 1.697232e-02, -2.79428e-03, 0.0),
    2: (-2.639549, -5.921848e-02, -3.634938e-02, 6.281154e-02, -5.662319e-02, 2.313664e-02, -3.580073e-03, 0.0),
    4: (-1.981018, -3.69759e-02, -4.716791e-03, 6.396635e-02, -4.043718e-02, 8.726069e-03, 0.0, 0.0),
    5: (-71.2483, -1.15174e-01, 1.720416e-01, -1.275162e-01, 4.763531e-02, -2.386024e-03, -1.723274e-03, 0.0),
    6: (-90.0, -1.365084e-01, 2.62076e-01, -1.991402e-01, 4.604655e-02, 2.276316e-02, -1.032304e-02, 0.0),
    7: (-39.97755, -1.094802e-02, 7.103608e-02, 2.406121e-02, -1.143001e-01, 9.110651e-02, -2.185041e-02, 0.0),
    8: (-4.462156, -1.526816e-01, 1.218295e-01, -2.552584e-01, 2.197867e-01, -9.469029e-02, 1.351945e-04, 9.849913e-03),
    9: (-6.729495, -1.369489e-01, 5.998043e-02, -5.736802e-02, -1.04125e-02, 3.692116e-02, -2.203984e-02, 5.156377e-03),
    10: (-3.797828, -9.536391e-02, 9.152542e-02, -9.40196e-02, 4.961492e-02, -8.481193e-03, 0.0, 0.0),
    11: (-0.6331515, -1.204918e-01, 2.39681e-01, -3.59125e-01, 3.105713e-01, -1.508265e-01, 3.90919e-02, -4.155029e-03),
    12: (-42.42392, 6.841911e-02, -1.19197e-01, 7.433897e-02, -2.532388e-02, 3.657082e-03, -9.968306e-05, -1.022505e-05),
    13: (-0.06548326, 4.710751e-03, -8.398765e-02, 6.253215e-02, -2.4777e-02, 5.317674e-03, -5.727238e-04, 2.403267e-05),
    14: (-0.1782668, -2.939513e-01, 1.151253e-01, -3.407465e-02, 8.8401e-03, -1.581511e-03, 1.557217e-04, -6.327736e-06),
    15: (-5.093506, -1.585272e-01, 7.590035e-02, -2.500785e-02, 5.419369e-03, -7.174275e-04, 5.179177e-05, -1.551165e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11169363B2/example-2")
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
