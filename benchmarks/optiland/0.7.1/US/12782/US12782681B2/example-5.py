"""US12782681B2/example-5: wide-angle lens, 7 elements, 2.245 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.245 / 2.5
HALF_FIELD = 55.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.458, 0.4, (1.53504, 55.7)),  # 1
    (2.118, 0.58, None),
    (INF, 0.15, None),  # 3: stop
    (-3.465, 0.49, (1.53504, 55.7)),
    (-1.376, 0.05, None),  # 5
    (8.119, 0.89, (1.53504, 55.7)),
    (-2.162, 0.08, None),
    (-1.407, 0.34, (1.6707, 19.3)),
    (-2.759, 0.1, None),
    (19.587, 0.78, (1.53504, 55.7)),  # 10
    (-7.259, 0.1, None),
    (-10.932, 0.4, (1.53504, 55.7)),
    (-2.257, 0.1, None),
    (1.51, 0.5, (1.6707, 19.3)),
    (0.936, 0.63, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.13, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.0, 2.47895e-01, -2.07611e-01, 1.92539e-01, -1.07413e-01, 2.80386e-02, 3.03216e-03, -2.57441e-03),
    2: (3.7758, 3.44844e-01, -4.37041e-03, -1.26955e+00, 6.22456e+00, -1.38639e+01, 1.65132e+01, -8.028e+00),
    4: (0.0, -1.23183e-01, -3.84616e-01, 1.29881e+00, -2.78564e+00, 0.0, 0.0, 0.0),
    5: (0.0, -1.05101e-01, 1.27912e-01, -8.19392e-01, 1.79775e+00, -1.83464e+00, 0.0, 0.0),
    6: (0.0, -4.5855e-02, 3.17041e-02, 9.22088e-03, -3.28449e-02, -3.76701e-03, 0.0, 0.0),
    7: (0.0, -1.35054e-01, 1.59987e-01, -9.10422e-02, 1.05087e-02, 0.0, 0.0, 0.0),
    8: (0.0, 1.63585e-01, 9.60355e-02, -8.29861e-02, 2.45568e-04, 1.31236e-02, 0.0, 0.0),
    9: (0.0, 1.00876e-01, 3.6042e-02, -3.91878e-02, 9.9113e-03, -5.81637e-04, 0.0, 0.0),
    10: (0.0, -9.01749e-02, 6.85541e-02, -1.39937e-02, 4.66725e-04, 0.0, 0.0, 0.0),
    11: (0.0, -1.92859e-01, 1.0818e-01, -1.78849e-02, 1.04349e-03, 0.0, 0.0, 0.0),
    12: (0.0, -5.90942e-02, 3.09392e-02, -8.946e-03, 1.30745e-03, 0.0, 0.0, 0.0),
    13: (0.0, 1.61211e-01, -5.92086e-02, 1.20593e-02, -9.47694e-04, 0.0, 0.0, 0.0),
    14: (-0.512936, -2.13959e-01, 5.36712e-02, -1.02618e-02, 3.48894e-04, 0.0, 0.0, 0.0),
    15: (-2.98502, -9.15929e-02, 3.21065e-02, -7.4885e-03, 1.05863e-03, -8.69042e-05, 3.07161e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782681B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
