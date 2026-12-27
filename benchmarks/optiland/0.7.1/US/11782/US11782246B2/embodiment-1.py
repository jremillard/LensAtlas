"""US11782246B2/embodiment-1: wide-angle lens, 5 elements, 1.758 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.758 / 2.31
HALF_FIELD = 55.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.643, None),  # 1: stop
    (12.191, 0.26, (1.5444, 55.82)),
    (2.278, 0.398, None),
    (4.503, 0.494, (1.5444, 55.82)),
    (-1.644, 0.229, None),  # 5
    (2.745, 0.203, (1.67, 19.39)),
    (2.192, 0.178, None),
    (-2.625, 0.709, (1.5444, 55.82)),
    (-0.636, 0.047, None),
    (2.041, 0.493, (1.67, 19.39)),  # 10
    (0.658, 0.499, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-95.354, 6.3937e-01, -1.3484e+00, 6.8717e+00, -3.0421e+01, 8.7664e+01, -1.5466e+02, 1.6147e+02, -9.194e+01, 2.1967e+01),
    3: (10.168, 1.1689e+00, -6.781e+00, 7.1708e+01, -4.0387e+02, 8.0584e+02, 2.6775e+03, -1.7855e+04, 3.5717e+04, -2.5618e+04),
    4: (-9.8643, 4.93e-01, -2.9779e+01, 8.1483e+02, -1.3446e+04, 1.3805e+05, -8.9592e+05, 3.5835e+06, -8.092e+06, 7.9123e+06),
    5: (-0.96775, -5.1095e-01, -1.2642e+00, 5.1412e+01, -7.4878e+02, 5.702e+03, -2.5516e+04, 6.7135e+04, -9.6299e+04, 5.7987e+04),
    6: (4.1093, -4.3103e-01, -5.6752e-01, -7.079e+00, 9.4055e+01, -4.6003e+02, 1.1925e+03, -1.7333e+03, 1.3184e+03, -4.0154e+02),
    7: (-9.1867, 2.1047e-01, -2.8254e+00, 9.6101e+00, -1.3478e+01, -4.3034e+00, 4.2712e+01, -6.1814e+01, 3.9621e+01, -9.8614e+00),
    8: (-43.544, 2.4549e-01, -2.319e-01, -3.0298e+00, 1.2896e+01, -1.9244e+01, 7.1129e+00, 1.1599e+01, -1.3431e+01, 4.1635e+00),
    9: (-0.94902, 6.8079e-01, -9.4474e-02, -5.7266e+00, 2.0776e+01, -3.772e+01, 3.998e+01, -2.4193e+01, 7.4674e+00, -8.5878e-01),
    10: (-72.192, 3.7437e-01, -1.5458e+00, 1.9655e+00, -5.6871e-01, -1.4397e+00, 1.9418e+00, -1.0779e+00, 2.8969e-01, -3.0808e-02),
    11: (-6.1137, 2.2724e-02, -4.4406e-01, 7.6607e-01, -7.1478e-01, 4.1012e-01, -1.4913e-01, 3.3625e-02, -4.3013e-03, 2.3891e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11782246B2/embodiment-1")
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
