"""US8654242B2/example-2: miniature camera lens, 5 elements, 3.75 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.75 / 2.8
HALF_FIELD = 37.846

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.746, 0.566, (1.5447, 56.15)),
    (-4.101, 0.107, None),
    (3.103, 0.3, (1.632, 23.41)),
    (1.47, 0.521, None),  # 5
    (-6748.984, 0.864, (1.5447, 56.15)),
    (-2.223, 0.4, None),
    (-1.645, 0.443, (1.5447, 56.15)),
    (-0.92, 0.156, None),
    (8.36, 0.411, (1.5447, 56.15)),  # 10
    (0.846, 0.515, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.1117, -1.8191e-02, -5.4308e-02, 3.4677e-02, -7.3865e-02, 2.4202e-02, 5.6543e-03),
    3: (15.396, -1.9406e-02, 2.3212e-02, -6.0179e-02, 1.4252e-01, -1.9915e-01, 1.1852e-01),
    4: (-15.2, -8.851e-02, 7.8604e-02, -1.7892e-02, 8.7562e-03, -2.3182e-03, -1.849e-03),
    5: (-4.186, -1.9576e-02, 4.2524e-02, -2.0641e-02, 2.2937e-02, -1.5231e-02, 2.9694e-03),
    6: (30.0, -6.9152e-03, -3.1152e-03, 1.3145e-03, -2.1262e-03, 2.0959e-03, -3.7192e-04),
    7: (-2.8868, -2.5831e-02, -1.1871e-02, 3.4459e-03, -2.0246e-03, -2.9501e-04, 4.6201e-04),
    8: (-7.3834, -3.4679e-02, 2.7118e-02, -1.345e-02, -4.6523e-03, 3.1923e-03, -5.9057e-04),
    9: (-4.8827, -1.1909e-02, 2.7798e-02, -1.0126e-02, 1.5346e-03, 9.8706e-05, -4.0028e-05),
    10: (-30.711, -1.3353e-01, 3.1976e-02, 4.5637e-04, -8.194e-04, 6.9868e-05, -3.5054e-07),
    11: (-5.997, -7.0594e-02, 2.1525e-02, -4.8949e-03, 5.1455e-04, -2.0944e-05, 4.0703e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-2")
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
