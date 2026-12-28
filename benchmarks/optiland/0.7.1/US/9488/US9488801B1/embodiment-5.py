"""US9488801B1/embodiment-5: miniature camera lens, 4 elements, 3.499 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.499 / 2.23
HALF_FIELD = 39.4014

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5229, 0.717, (1.515, 56.55)),  # 1: stop
    (-89.862389, 0.04, None),
    (15.692725, 0.29, (1.642, 22.46)),
    (3.936432, 0.488, None),
    (-2.697141, 0.968, (1.544, 56.09)),  # 5
    (-0.852819, 0.03, None),
    (90.0, 0.6, (1.515, 56.55)),
    (0.913606, 0.277, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1571382, -1.030087e-02, -8.288238e-02, 2.543792e-01, -6.701041e-01, 8.13879e-01, -5.558668e-01, 1.073077e-01, 0.0, 0.0),
    2: (-1063.089, -9.738365e-02, -2.249637e-01, -2.624638e-01, 1.916199e+00, -3.292123e+00, 2.574033e+00, -8.357221e-01, 0.0, 0.0),
    3: (-881.7809, -8.268257e-03, -5.266768e-02, -1.737835e+00, 8.257505e+00, -1.878466e+01, 2.553742e+01, -2.056678e+01, 8.916153e+00, -1.593755e+00),
    4: (10.16053, 6.737801e-02, 7.460937e-04, -3.774073e-01, 1.453412e+00, -2.444139e+00, 2.137602e+00, -7.36519e-01, 0.0, 0.0),
    5: (5.975077, 2.985012e-02, 2.374905e-02, -5.711311e-01, 2.078226e+00, -4.004345e+00, 4.945266e+00, -3.765965e+00, 1.57823e+00, -2.780493e-01),
    6: (-6.447877, -5.955323e-01, 1.590117e+00, -3.449292e+00, 5.226491e+00, -5.323991e+00, 3.573399e+00, -1.497312e+00, 3.516998e-01, -3.52088e-02),
    7: (0.0, -4.330723e-01, 2.910066e-01, -1.678774e-01, 5.804297e-02, -9.712275e-03, 1.825935e-03, -1.279563e-03, 4.270377e-04, -4.804801e-05),
    8: (-3.628721, -1.873545e-01, 1.191542e-01, -5.178869e-02, 1.065338e-02, 5.070161e-04, -7.535001e-04, 1.462378e-04, -9.673083e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488801B1/embodiment-5")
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
