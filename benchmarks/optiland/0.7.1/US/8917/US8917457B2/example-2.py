"""US8917457B2/example-2: miniature camera lens, 5 elements, 4.956 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3  # not given in the patent
EPD = 4.956 / 2.88
HALF_FIELD = 36.366

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.571, 0.875, (1.5447, 56.15)),  # 1
    (15.189, 0.055, None),
    (INF, 0.05, None),  # 3: stop
    (7.824, 0.1, (1.632, 23.41)),
    (1.95, 0.308, None),  # 5
    (40.312, 0.412, (1.632, 23.41)),
    (-17.171, 0.761, None),
    (-5.611, 1.021, (1.5447, 56.15)),
    (-1.402, 0.584, None),
    (-2.423, 0.45, (1.5447, 56.15)),  # 10
    (3.471, 0.44, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.8313, -1.0268e-02, -4.2689e-03, -4.3147e-03, 4.2401e-03, -2.4172e-03, -7.5305e-04),
    2: (68.651, 8.9811e-02, -2.9703e-02, 6.1974e-02, -1.1922e-02, 2.5853e-02, 1.7162e-02),
    4: (-70.0, -5.6006e-02, 1.071e-01, -1.7971e-01, 8.7586e-02, -2.3393e-03, 9.7877e-05),
    5: (-8.8402, 3.9474e-02, 7.2314e-02, -1.2762e-01, 9.1917e-02, -2.7951e-02, 2.616e-04),
    6: (70.0, -5.2533e-03, -3.9345e-03, 2.2647e-02, -9.9634e-03, 6.7941e-03, -5.7345e-03),
    7: (-70.0, -7.644e-04, 8.4281e-03, -1.8005e-02, 1.6989e-02, -4.8745e-03, -2.5855e-04),
    8: (3.2625, -1.6212e-02, 1.1989e-02, -2.2181e-03, -6.2548e-04, 4.6498e-04, -7.1685e-05),
    9: (-2.8792, -4.2948e-02, 1.0855e-02, -7.1437e-04, 4.395e-04, -7.5454e-05, -1.0303e-06),
    10: (-7.5911, -4.3692e-02, 1.1221e-02, -3.0259e-04, -1.7435e-04, 2.2224e-05, -8.5489e-07),
    11: (-22.43, -2.5878e-02, 4.0604e-03, -6.4925e-04, 7.1685e-05, -4.1703e-06, 9.6628e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8917457B2/example-2")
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
