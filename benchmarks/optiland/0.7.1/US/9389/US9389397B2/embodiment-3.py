"""US9389397B2/embodiment-3: miniature camera lens, 6 elements, 4.571 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.555  # um
STOP = 1
EPD = 4.571 / 1.8
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, index at the wavelength
    (INF, -0.37782, None),  # 1: stop
    (2.38739, 0.546934, 1.565),
    (41.62105, 0.123417, None),
    (5.35768, 0.23, 1.632),
    (2.93729, 0.742554, None),  # 5
    (-6.03048, 0.201679, 1.65),
    (-15.1044, 0.222624, None),
    (4.5665, 0.735224, 1.565),
    (3.97988, 0.358686, None),
    (4.04449, 1.176546, 1.565),  # 10
    (-1.85066, 0.510832, None),
    (-2.85482, 0.429356, 1.53),
    (2.45754, 0.5, None),
    (INF, 0.2, 1.517),
    (INF, 0.320111, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.691218, 1.92155e-02, 1.09922e-03, 9.48316e-05, 3.69343e-06, 0.0, 0.0),
    3: (7.005724, 4.02625e-03, 1.16981e-03, -1.42171e-03, 4.4191e-04, 0.0, 0.0),
    4: (10.777799, -4.27409e-02, 1.40113e-02, -5.72602e-03, 7.01429e-04, 0.0, 0.0),
    5: (-11.1837, 1.39587e-02, -1.25346e-02, 7.09896e-03, -3.3618e-03, 0.0, 0.0),
    6: (7.60619, -3.4427e-02, -2.60086e-02, 8.15697e-03, -7.671e-04, 0.0, 0.0),
    7: (50.0, -5.06902e-02, 4.43437e-03, -2.05814e-03, 3.13508e-03, 0.0, 0.0),
    8: (-50.0, -2.04996e-02, 2.34922e-03, -2.01359e-05, -1.86406e-05, 0.0, 0.0),
    9: (-49.02411, -3.01805e-02, 1.23606e-03, -8.41138e-04, 8.56861e-05, 0.0, 0.0),
    10: (-40.387297, -3.34541e-03, -9.0918e-04, 1.3272e-04, -6.0943e-05, 1.04686e-05, -9.36491e-07),
    11: (-2.728548, 4.80156e-03, 6.64625e-05, 4.37731e-05, 7.78775e-06, 2.83124e-06, -5.72942e-07),
    12: (-1.48407, -3.12555e-03, -2.52466e-03, 1.30158e-04, 5.39594e-05, 4.2278e-06, -9.45852e-07),
    13: (-9.896071, -1.13563e-02, 3.79742e-04, -2.06218e-05, -4.90125e-08, 3.48566e-08, -6.36169e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9389397B2/embodiment-3")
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
            material=IdealMaterial(glass) if glass else "air",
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
