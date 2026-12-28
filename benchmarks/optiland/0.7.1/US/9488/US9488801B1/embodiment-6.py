"""US9488801B1/embodiment-6: miniature camera lens, 4 elements, 3.5 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.5 / 2.23
HALF_FIELD = 39.4017

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.56453, 0.748, (1.515, 56.55)),  # 1: stop
    (-90.0, 0.044, None),
    (10.628269, 0.29, (1.642, 22.46)),
    (3.528062, 0.492, None),
    (-2.991183, 0.957, (1.544, 56.09)),  # 5
    (-0.841921, 0.03, None),
    (75.151532, 0.57, (1.515, 56.55)),
    (0.87958, 0.279, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1471332, -1.114494e-02, -8.489585e-02, 2.562717e-01, -6.738303e-01, 8.281685e-01, -5.558668e-01, 1.073077e-01, 0.0, 0.0),
    2: (-1063.089, -2.185415e-01, 9.114441e-02, -2.487727e-01, 3.80749e-01, -1.103433e-01, -2.045879e-01, 8.919934e-02, 0.0, 0.0),
    3: (-881.7809, -8.349209e-02, 3.747543e-02, -1.05117e+00, 5.123206e+00, -1.241264e+01, 1.808955e+01, -1.550777e+01, 7.077524e+00, -1.318581e+00),
    4: (6.007459, 2.629573e-02, 5.451529e-02, -3.551174e-01, 1.231e+00, -2.05875e+00, 1.806683e+00, -6.235037e-01, 0.0, 0.0),
    5: (7.236101, 1.126781e-02, 1.573676e-01, -1.189157e+00, 3.606609e+00, -6.438781e+00, 7.496469e+00, -5.466782e+00, 2.221444e+00, -3.811012e-01),
    6: (-6.081547, -5.135853e-01, 1.333901e+00, -2.964713e+00, 4.584002e+00, -4.753545e+00, 3.247978e+00, -1.382603e+00, 3.287134e-01, -3.317522e-02),
    7: (-60.81157, -1.476237e-01, -2.26635e-02, 9.400952e-02, -5.020964e-02, 1.251071e-02, -1.553394e-03, 7.609222e-05, 0.0, 0.0),
    8: (-5.793338, -1.114576e-01, 5.833245e-02, -2.444296e-02, 7.150626e-03, -1.378744e-03, 1.547448e-04, -7.563403e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488801B1/embodiment-6")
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
