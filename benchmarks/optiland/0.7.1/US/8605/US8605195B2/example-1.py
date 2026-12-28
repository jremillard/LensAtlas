"""US8605195B2/example-1: miniature camera lens, 4 elements, 4.888 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.888 / 2.8
HALF_FIELD = 35.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.816, 0.689, (1.5447, 56.2)),  # 1
    (1124000.0, 0.026, None),
    (INF, 0.101, None),  # 3: stop
    (-25.691, 0.588, (1.632, 23.4)),
    (4.111, 0.834, None),  # 5
    (-5.771, 1.165, (1.5447, 56.2)),
    (-1.531, 0.667, None),
    (-4.817, 0.5, (1.5447, 56.2)),
    (2.375, 0.484, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.523408, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.08379, 1.0287e-02, 4.0833e-03, 3.0554e-03, 3.6443e-03, 0.0, 0.0),
    2: (-50.001, 5.6254e-02, -1.8541e-02, 6.1624e-03, -2.909e-03, 0.0, 0.0),
    4: (49.999, 6.6688e-02, -4.4421e-02, -1.2524e-02, 2.9366e-02, -2.2744e-02, 0.0),
    5: (-2.9162, 6.7961e-02, 3.0382e-03, -3.7774e-02, 4.1627e-02, -1.3557e-02, 0.0),
    6: (-11.58, -2.1222e-02, -1.9621e-02, 1.8968e-02, -7.5413e-03, 1.2527e-03, 0.0),
    7: (-4.5778, -1.0428e-01, 5.0051e-02, -2.5796e-02, 8.5558e-03, -1.0269e-03, 0.0),
    8: (0.05263, -8.9642e-02, 2.6541e-02, -9.755e-04, -4.9329e-04, 7.2438e-05, -3.1112e-06),
    9: (-12.208, -5.1175e-02, 1.2227e-02, -2.0305e-03, 2.0147e-04, -9.8778e-06, 1.662e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8605195B2/example-1")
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
