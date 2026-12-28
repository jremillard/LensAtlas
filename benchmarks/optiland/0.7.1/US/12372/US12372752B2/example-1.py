"""US12372752B2/example-1: camera lens, 6 elements, 13 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 13 / 2.88
HALF_FIELD = 31.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.172, 0.75, (1.788, 47.4)),  # 1
    (12.606, 0.86, None),
    (INF, 0.42, None),  # 3: stop
    (6.266, 0.9, (1.883, 40.8)),
    (-115.141, 0.4, (1.72825, 28.5)),  # 5
    (4.413, 1.89, None),
    (-11.615, 0.8, (1.6707, 19.3)),
    (-68.826, 0.46, None),
    (-6.873, 1.25, (1.6155, 25.8)),
    (-4.882, 0.61, None),  # 10
    (7.239, 1.9, (1.535, 56)),
    (8.458, 5.108663, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -1.17343e-02, 6.62086e-04, 7.11821e-05, -1.57795e-05, 1.24628e-07, 0.0),
    8: (0.0, -9.33591e-03, 9.1048e-04, -5.56359e-05, 1.86493e-06, -2.51762e-08, 0.0),
    9: (0.0, 8.82669e-03, -7.18264e-04, 3.71234e-05, -8.01992e-07, 8.77474e-10, 0.0),
    10: (0.0, 3.9216e-03, 9.31874e-05, -8.10394e-06, 2.9102e-07, -2.38551e-09, 0.0),
    11: (0.0, -7.49451e-03, 3.07261e-04, -5.64465e-06, 9.78774e-10, 1.44863e-09, -1.61988e-11),
    12: (0.0, -6.85204e-03, 2.8222e-04, -1.01045e-05, 2.47381e-07, -3.2854e-09, 1.78261e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372752B2/example-1")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
