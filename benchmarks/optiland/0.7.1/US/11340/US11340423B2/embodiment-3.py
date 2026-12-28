"""US11340423B2/embodiment-3: miniature camera lens, 6 elements, 4.089 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.089 / 1.89
HALF_FIELD = 39.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.39, 0.691, (1.5439, 55.95)),
    (-3.59, 0.02, None),
    (4.715, 0.23, (1.6713, 19.24)),
    (2.299, 0.071, None),  # 5
    (6.196, 0.52, (1.5439, 55.95)),
    (13.037, 0.344, None),
    (2.994, 0.202, (1.6713, 19.24)),
    (2.367, 0.274, None),
    (18.281, 0.518, (1.5439, 55.95)),  # 10
    (-2.284, 0.576, None),
    (-4.43, 0.489, (1.5352, 56.12)),
    (2.339, 0.361, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.0286, -3.3088e-02, 4.2382e-02, -2.3844e-01, 5.0685e-01, -5.588e-01, 3.8611e-01, -2.4055e-01, 1.3728e-01, -3.8127e-02),
    3: (-15.416, 6.0188e-02, -1.3319e-01, 2.3893e-01, -3.5986e-01, 2.5454e-01, 1.3281e-02, -8.6377e-02, -1.2562e-02, 2.6849e-02),
    4: (0.0, -3.5336e-02, 8.5267e-02, 1.3378e-01, -7.991e-01, 8.2253e-01, 1.1805e-01, -6.8124e-01, 3.3816e-01, -1.8331e-02),
    5: (-0.28893, -1.7902e-01, 3.1192e-01, 3.2182e-01, -1.4349e+00, 9.6927e-01, -1.8052e-01, 4.076e-01, -2.5577e-01, -3.7976e-02),
    6: (0.0, 2.685e-02, -6.3227e-02, 1.7948e+00, -6.3849e+00, 1.2722e+01, -1.6957e+01, 1.3253e+01, -4.5511e+00, 1.9246e-01),
    7: (0.0, -4.0804e-02, 6.4689e-02, -8.0254e-02, -3.1493e-02, -2.1915e-03, 2.3604e-02, 1.0823e-02, -5.755e-02, 2.8656e-02),
    8: (0.0, -3.0174e-01, 1.3985e-01, 7.3437e-02, -2.2154e-01, 2.4166e-01, -3.8735e-01, 3.9962e-01, -1.6619e-01, -1.8705e-02),
    9: (-0.79543, -2.9462e-01, 8.323e-02, 1.4241e-01, -2.3154e-01, 1.7131e-01, -6.6795e-02, 8.9158e-03, -1.8173e-03, 2.7897e-03),
    10: (0.0, 7.5665e-04, -9.1957e-02, 3.7776e-02, -1.0432e-02, 1.0446e-03, -1.6697e-03, 1.574e-03, 1.21e-04, -4.8784e-04),
    11: (-5.0754, 3.4413e-02, -6.1824e-03, -1.0173e-03, -8.0126e-05, -4.6301e-05, 4.5838e-05, 1.6282e-06, -1.8614e-06, -1.1563e-06),
    12: (-2.7903, -1.7509e-01, 7.7629e-02, -9.181e-03, -9.4771e-04, 1.8346e-04, 3.8136e-05, -1.0593e-05, 7.8223e-07, -1.1149e-08),
    13: (-10.21, -1.2491e-01, 6.4991e-02, -2.543e-02, 6.5505e-03, -1.0934e-03, 1.1123e-04, -6.3351e-06, 1.5963e-07, 1.1911e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340423B2/embodiment-3")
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
