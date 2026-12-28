"""US9547154B2/embodiment-4: miniature camera lens, 4 elements, 2.344 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.344 / 2.07
HALF_FIELD = 44.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.54478222, 0.487, (1.544, 56.09)),
    (16.7930775, 0.001, None),
    (INF, 0.24, None),
    (12.0808192, 0.2, (1.642, 22.46)),  # 5
    (5.082491689, 0.186, None),
    (-0.89540048, 0.432, (1.544, 52.9)),
    (-0.679833885, 0.025, None),
    (1.365501136, 0.497, (1.544, 56.09)),
    (0.872742597, 0.266, None),  # 10
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-17.31429, 4.737695e-01, -1.039006e+00, -1.297225e+00, 1.306553e+01, -3.028718e+01, 1.800632e+01, 0.0, 0.0, 0.0),
    3: (-0.00000267667, -4.074658e-01, 5.144696e-01, -4.728974e+00, 1.163796e+01, -1.31964e+01, 3.838551e+00, 0.0, 0.0, 0.0),
    5: (-0.03678229, -1.019036e+00, 4.333086e+00, -3.49976e+01, 1.057741e+02, -1.367989e+02, 6.617539e+01, 0.0, 0.0, 0.0),
    6: (-89.98956, -3.726537e-01, 2.020889e+00, -9.038652e+00, 1.733202e+01, -1.528333e+01, 5.116787e+00, 0.0, 0.0, 0.0),
    7: (-0.11309, 8.180921e-01, -2.330334e+00, 2.182057e+01, -8.031341e+01, 1.426075e+02, -1.245757e+02, 4.329677e+01, 0.0, 0.0),
    8: (-3.865357, -8.631224e-01, 1.636988e+00, 5.831143e-01, -1.396189e+01, 4.769059e+01, -8.343037e+01, 8.312053e+01, -4.494637e+01, 1.023251e+01),
    9: (-0.1274781, -5.256318e-01, 5.968521e-01, -1.021886e+00, 1.431483e+00, -1.581217e+00, 1.282935e+00, -6.792613e-01, 2.030504e-01, -2.576893e-02),
    10: (-4.365098, -3.166917e-01, 6.016502e-01, -1.060367e+00, 1.278886e+00, -1.021661e+00, 5.266889e-01, -1.670045e-01, 2.944449e-02, -2.201968e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9547154B2/embodiment-4")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
