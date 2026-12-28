"""US12585087B2/example-3: wide-angle lens, 9 elements, 5.95 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.95 / 2.4
HALF_FIELD = 52.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.939, 0.6, (1.5316, 55.8)),  # 1
    (-6.424, 0.1, None),
    (-25.125, 0.5, (1.5316, 55.8)),
    (5.29, 0.43, None),
    (2.267, 0.51, (1.5665, 37.6)),  # 5
    (2.818, 0.78, None),
    (INF, 0.1, None),  # 7: stop
    (9.497, 1.04, (1.5316, 55.8)),
    (-8.508, 0.1, None),
    (-21.08, 1.13, (1.5316, 55.8)),  # 10
    (-3.786, 0.56, None),
    (-2.377, 0.5, (1.6707, 19.3)),
    (-4.105, 0.23, None),
    (4.056, 0.73, (1.5316, 55.8)),
    (4.37, 0.61, None),  # 15
    (-40.44, 0.99, (1.5316, 55.8)),
    (-2.574, 0.18, None),
    (6.294, 1.1, (1.5439, 56)),
    (1.794, 0.93, None),
    (INF, 0.4, (1.51633, 64.1)),  # 20
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 9.3099e-03, -3.5824e-04, 9.54582e-06, 0.0, 0.0),
    2: (0.0, 2.66359e-02, -1.99812e-03, 8.41741e-05, 0.0, 0.0),
    3: (0.0, 3.79372e-02, -1.391e-03, 7.73195e-05, 0.0, 0.0),
    4: (0.0, 8.30544e-03, 7.72943e-03, -1.08878e-03, 0.0, 0.0),
    5: (0.0, -2.54322e-02, 8.6579e-03, -2.23637e-03, 0.0, 0.0),
    6: (0.0, -8.83911e-04, 6.29663e-03, -5.82958e-04, 0.0, 0.0),
    8: (0.0, -4.91809e-04, -1.28244e-03, 7.44474e-04, -3.78859e-04, 0.0),
    9: (0.0, -2.1454e-02, 5.52579e-04, 6.02977e-04, -2.37941e-04, 0.0),
    10: (0.0, -2.05109e-02, 1.13226e-03, 0.0, 0.0, 0.0),
    11: (0.0, -1.67901e-02, -1.60115e-05, 0.0, 0.0, 0.0),
    12: (0.0, 6.79112e-03, 3.43251e-03, -1.30171e-04, 0.0, 0.0),
    13: (0.0, 6.45622e-04, 2.61491e-03, -1.91434e-04, 0.0, 0.0),
    14: (-1.00267, -1.59819e-02, 6.1822e-04, -3.03179e-05, 0.0, 0.0),
    15: (0.0, -1.07829e-02, -6.02261e-04, 3.40396e-05, 0.0, 0.0),
    16: (0.0, 1.73588e-02, -2.24424e-03, 5.78829e-05, 0.0, 0.0),
    17: (-6.98573, 2.38584e-02, -2.67059e-03, 1.18642e-04, -2.10872e-06, 0.0),
    18: (-10.0, -3.85591e-03, -9.68384e-04, 1.09785e-04, -4.38561e-06, 6.22138e-08),
    19: (-5.64269, -5.83331e-03, 3.04762e-04, -1.56297e-05, 4.14627e-07, -4.26432e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12585087B2/example-3")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
