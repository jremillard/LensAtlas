"""US10007087B2/embodiment-3: miniature camera lens, 3 elements, 3.042 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.042 / 1
HALF_FIELD = 37.4961

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.572235254, 4.422, (1.661, 20.4)),  # 1
    (1.389780376, 2.462, None),
    (INF, 0.263, None),  # 3: stop
    (5.854026839, 2.18, (1.565, 58)),
    (-3.669977056, 1.627, None),  # 5
    (3.24157329, 2.704, (1.565, 58)),
    (-4.387987585, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.14078, 1.402777e-03, 8.844244e-05, -3.695863e-06, 1.07347e-07),
    2: (-0.4163562, 9.355906e-03, 6.981563e-03, -3.257234e-03, 5.055913e-04),
    4: (2.243458, -6.718266e-03, 3.472609e-04, -1.634261e-06, -2.329765e-06),
    5: (-0.9109933, -6.110447e-03, 4.811993e-04, -4.461151e-05, 5.917466e-06),
    6: (-0.6634212, -3.53894e-03, 6.276062e-04, -1.772921e-05, -1.470435e-06),
    7: (-14.35101, 1.950009e-02, -1.704415e-03, 3.281701e-04, -1.773856e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007087B2/embodiment-3")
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
