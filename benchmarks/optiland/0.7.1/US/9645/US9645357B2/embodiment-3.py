"""US9645357B2/embodiment-3: miniature camera lens, 6 elements, 4.572 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.572 / 1.6
HALF_FIELD = 40.007

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.028, None),  # 1: stop
    (3.349506148, 0.586, (1.565, 54.5)),
    (-14.1944866, 0.112, None),
    (3.513736031, 0.23, (1.632, 23.4)),
    (2.273980151, 0.792, None),  # 5
    (-2.937749329, 0.23, (1.632, 23.4)),
    (-5.485288445, 0.05, None),
    (8.951329782, 0.598, (1.565, 58)),
    (-10.24098253, 0.122, None),
    (-7.555047552, 2.524, (1.565, 58)),  # 10
    (-1.363895967, 0.05, None),
    (3.712790699, 0.825, (1.583, 30.2)),
    (1.022774784, 1.0, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.376, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.081869, 4.039353e-03, 6.769369e-04, -7.540334e-04, 3.718752e-04, 0.0, 0.0),
    3: (50.0, 3.159991e-02, -1.04561e-02, 2.526804e-03, 6.638899e-05, 0.0, 0.0),
    4: (-22.37089, -1.401848e-03, -5.797617e-03, 4.742299e-04, 5.740184e-04, 0.0, 0.0),
    5: (-9.38738, -1.160741e-02, -4.928753e-03, -1.070303e-03, 3.618635e-04, 0.0, 0.0),
    6: (-6.242281, -3.090551e-03, -6.399425e-03, -3.618382e-03, 8.294388e-05, 0.0, 0.0),
    7: (4.540183, 3.461925e-02, -4.887575e-04, -1.159724e-04, -7.67556e-05, 0.0, 0.0),
    8: (-50.0, -2.42835e-02, 5.012202e-03, -4.24391e-04, 9.955141e-06, 0.0, 0.0),
    9: (21.4547, -3.214974e-02, 1.288848e-03, 6.045645e-04, 1.602566e-04, 0.0, 0.0),
    10: (7.838327, -8.409155e-03, -5.700005e-04, 9.756202e-04, 2.050466e-04, -8.26664e-05, 6.502298e-06),
    11: (-3.404911, -1.617007e-02, 8.681852e-04, 2.760201e-05, -3.558195e-05, 4.063189e-06, -3.122875e-08),
    12: (-32.43002, -5.505504e-03, -3.218603e-03, 4.274671e-04, -4.483038e-06, -1.113874e-06, 9.7553e-10),
    13: (-4.071112, -8.140907e-03, 1.10733e-04, 3.597533e-05, -5.224011e-06, 2.134032e-07, -3.32753e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9645357B2/embodiment-3")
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
