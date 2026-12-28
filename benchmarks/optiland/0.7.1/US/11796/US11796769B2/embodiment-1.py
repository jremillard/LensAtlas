"""US11796769B2/embodiment-1: miniature camera lens, 5 elements, 5.36 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.36 / 2.2
HALF_FIELD = 31.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (2.138, 1.008, (1.5444, 55.82)),
    (-12.262, 0.209, None),
    (-6.861, 0.343, (1.661, 20.53)),
    (6.07, 0.42, None),  # 5
    (9.645, 0.374, (1.661, 20.53)),
    (69.977, 0.202, None),
    (-3.588, 0.487, (1.5444, 55.82)),
    (-2.334, 1.234, None),
    (4.937, 0.53, (1.5236, 55.69)),  # 10
    (1.678, 0.492, None),
    (INF, 0.276, (1.5168, 64.17)),
    (INF, 0.433, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.07292, -8.2604e-03, -8.0601e-03, 6.2792e-03, -1.2849e-02, 9.5222e-03, -4.4923e-03, 8.4881e-04, 0.0),
    3: (41.801, -3.9455e-02, 3.0051e-02, -1.876e-02, -7.2923e-03, 1.3112e-02, -5.5542e-03, 7.863e-04, 0.0),
    4: (-67.344, -4.7994e-02, 1.4865e-01, -1.3928e-01, 6.6204e-02, -3.9539e-03, -6.5629e-03, 1.6769e-03, 0.0),
    5: (23.642, -3.9107e-02, 1.3906e-01, -1.4121e-01, 7.8137e-02, -2.3439e-02, 3.5221e-03, -2.0698e-04, 0.0),
    6: (-39.17, -1.3834e-01, 2.8487e-02, 1.1673e-03, -7.3972e-02, 8.0097e-02, -4.6951e-02, 1.2873e-02, 0.0),
    7: (-59.433, -1.3226e-01, 3.4368e-02, 2.1407e-02, -7.7644e-02, 8.6302e-02, -5.3502e-02, 1.8444e-02, -2.5811e-03),
    8: (-16.881, -1.0277e-01, 7.9252e-02, -1.9305e-03, -8.149e-03, 8.3639e-04, 4.7866e-04, -9.1617e-05, 0.0),
    9: (-0.9145, -2.5631e-02, 3.7692e-02, -1.16e-02, 7.8985e-03, -3.6712e-03, 7.3678e-04, -5.5631e-05, 0.0),
    10: (-1.349, -1.8733e-01, 8.2442e-02, -2.8028e-02, 6.4218e-03, -8.5241e-04, 5.9708e-05, -1.7381e-06, 0.0),
    11: (-6.527, -7.6671e-02, 2.9945e-02, -8.5314e-03, 1.5158e-03, -1.6248e-04, 9.4705e-06, -2.2044e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11796769B2/embodiment-1")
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
