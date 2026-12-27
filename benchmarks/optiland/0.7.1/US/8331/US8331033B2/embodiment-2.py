"""US8331033B2/embodiment-2: miniature camera lens, 6 elements, 3.754 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.754 / 3.2
HALF_FIELD = 41.23235

ROWS = [  # radius, thickness, (index, Abbe number)
    (-55.6233, 0.55, (1.7432, 49.34)),  # 1
    (4.3538, 2.6584, None),
    (4.7889, 0.8271, (1.63493, 23.89)),
    (10.0506, 4.35777, None),
    (INF, 0.0, None),  # 5: stop
    (2.1627, 1.2014, (1.53071, 55.67)),
    (-4.5237, 0.2, None),
    (-22.7535, 0.5, (1.63493, 23.89)),
    (2.6428, 0.2018, None),
    (2.2752, 0.8843, (1.53071, 55.67)),  # 10
    (1.8986, 1.38855, None),
    (43.0787, 1.5853, (1.63493, 23.89)),
    (-8.6832, 0.8454, None),
    (INF, 0.4, (1.51633, 64.14)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.0, -3.505e-04, -2.9877e-05, 1.2697e-06),
    2: (-2.2356, 2.3132e-03, -1.3396e-04, 3.2976e-06),
    3: (-5.0, 3.9494e-03, -7.5246e-04, 1.2324e-04),
    4: (-5.0, -6.9865e-04, -3.5969e-04, 1.3333e-04),
    6: (-0.9253, 7.7157e-03, 1.4966e-03, 3.696e-04),
    7: (-3.833, 3.2496e-02, -7.6552e-03, 3.3221e-04),
    8: (5.0, 5.2474e-02, -1.464e-02, -1.7927e-03),
    9: (-1.1017, 5.8179e-02, 1.0094e-02, -3.1682e-03),
    10: (-1.1413, -2.8077e-03, 7.8721e-03, -7.6138e-04),
    11: (-3.0502, 2.4355e-02, -1.0338e-02, 2.0293e-03),
    12: (-5.0, -3.0138e-03, 8.8735e-04, -2.0557e-05),
    13: (2.9075, -2.3112e-03, 6.1173e-04, 3.0823e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8331033B2/embodiment-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
