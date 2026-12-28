"""US8605195B2/example-4: miniature camera lens, 4 elements, 5.086 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.086 / 2.8
HALF_FIELD = 34.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.672, 0.747, (1.5447, 56.2)),  # 1
    (-8.303, -0.039, None),
    (INF, 0.139, None),  # 3: stop
    (-6.343, 0.401, (1.632, 23.4)),
    (6.928, 0.735, None),  # 5
    (-2.575, 1.53, (1.5447, 56.2)),
    (-1.289, 0.358, None),
    (-3.218, 0.5, (1.5447, 56.2)),
    (2.763, 0.685, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.514286, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.43621, 5.2489e-03, -2.672e-02, 2.8548e-02, -3.0336e-02, 0.0, 0.0),
    2: (-50.0, 2.4124e-02, -3.7816e-02, -2.3718e-02, 1.2532e-02, 0.0, 0.0),
    4: (-50.0, 1.132e-01, -4.5423e-02, -2.445e-02, 6.1165e-02, -1.7268e-02, 0.0),
    5: (-25.694, 1.3699e-01, -1.8304e-02, 1.1632e-02, 1.2867e-02, 2.391e-02, 0.0),
    6: (1.6704, -3.9931e-02, -5.3281e-02, 5.6912e-02, -5.3272e-02, 1.0669e-02, 0.0),
    7: (-3.9432, -1.113e-01, 5.8456e-02, -2.9063e-02, 9.4954e-03, -1.1296e-03, 0.0),
    8: (-1.4244, -6.3293e-02, 2.1853e-02, -8.0112e-04, -4.6267e-04, 6.872e-05, -2.9564e-06),
    9: (-22.197, -5.4411e-02, 1.3155e-02, -2.3016e-03, 2.2512e-04, -1.0325e-05, 1.8137e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605195B2/example-4")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
