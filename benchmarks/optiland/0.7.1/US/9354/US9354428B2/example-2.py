"""US9354428B2/example-2: miniature camera lens, 6 elements, 3.01 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.01 / 2.5
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (1.5943, 0.412, (1.544, 55.57)),
    (-5.6906, 0.06, None),
    (-10.6023, 0.261, (1.614, 25.58)),
    (-13.6178, 0.084, None),  # 5
    (-2.929, 0.19, (1.614, 25.58)),
    (6.8139, 0.161, None),
    (3.9851, 0.321, (1.544, 55.57)),
    (-4.6714, 0.341, None),
    (-1.2759, 0.334, (1.544, 55.57)),  # 10
    (-0.6115, 0.066, None),
    (-74.3815, 0.416, (1.535, 56.16)),
    (0.6866, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.537, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.76, 3.106e-01, -9.217e-01, 1.653e+00, -3.141e+00, 1.427e+00, -6.872e-01),
    3: (0.0, -1.927e-01, -1.23e-01, -7.112e-01, 3.549e+00, -1.026e+01, 8.852e+00),
    4: (0.0, -9.717e-02, -7.448e-02, 1.374e+00, -9.45e+00, 2.066e+01, -1.709e+01),
    5: (0.0, -1.049e-01, -1.94e-01, 5.043e-01, -4.106e+00, 6.905e+00, -3.702e+00),
    6: (-40.65, -3.222e-01, 2.667e-02, 1.797e+00, -4.686e+00, 4.103e+00, 0.0),
    7: (70.01, -1.157e-01, -9.919e-03, 7.145e-01, -6.355e-01, -4.13e-02, 0.0),
    8: (14.69, -1.686e-01, 1.895e-01, -1.084e+00, 2.567e+00, -2.807e+00, 1.114e+00),
    9: (-1.05, -8.18e-02, 2.017e-02, 4.304e-02, 4.389e-02, 0.0, 0.0),
    10: (0.3782, 7.826e-02, 9.192e-02, 2.117e-02, 4.23e-02, 0.0, 0.0),
    11: (-3.845, -2.079e-01, 5.176e-01, -7.36e-01, 6.36e-01, -2.23e-01, 1.045e-02),
    12: (0.0, -8.998e-02, -1.059e-01, 4.358e-02, 8.555e-03, 9.935e-03, -5.867e-03),
    13: (-7.174, -1.38e-01, 7.649e-02, -4.315e-02, 1.518e-02, -2.963e-03, 2.386e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9354428B2/example-2")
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
