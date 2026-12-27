"""US8913329B1/embodiment-4: miniature camera lens, 5 elements, 2.78 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.78 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.384, 0.439, (1.544, 55.9)),  # 1
    (16.635, 0.03, None),
    (INF, 0.183, None),  # 3: stop
    (-3.424, 0.202, (1.639, 23.5)),
    (-5.396, 0.219, None),  # 5
    (97.686, 0.202, (1.639, 23.5)),
    (6.559, 0.143, None),
    (-1.483, 0.679, (1.535, 55.7)),
    (-0.789, 0.03, None),
    (1.77, 0.527, (1.535, 55.7)),  # 10
    (0.794, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.387, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.862, 4.6184e-01, -6.92e-01, 8.0481e-01, -5.4858e-01, -1.3081e-01, 1.5632e-01, 0.0),
    2: (-1.8293, -2.3618e-02, -3.6764e-02, -4.8884e-01, 1.6328e+00, -2.4191e+00, 1.4373e+00, 0.0),
    4: (6.5504, 2.9427e-02, -1.9999e-01, 8.0874e-01, -1.8886e+00, 4.5714e+00, -3.2379e+00, 0.0),
    5: (20.0, -1.8143e-01, 1.183e-01, -2.5895e-01, -9.6994e-01, 6.7551e+00, -6.1205e+00, 0.0),
    6: (20.0, -1.0294e+00, 1.5642e+00, -1.0138e+01, 2.4089e+01, -1.7071e+01, 0.0, 0.0),
    7: (-7.8574, -2.8741e-01, -9.8172e-01, 6.3224e+00, -1.8736e+01, 3.0925e+01, -2.637e+01, 9.0063e+00),
    8: (-30.0, -3.981e-01, 1.7224e+00, -2.443e+00, 8.489e-01, 1.1033e+00, -8.5e-01, 0.0),
    9: (-2.2551, -4.0519e-01, 8.6209e-01, -1.5972e+00, 1.9693e+00, -1.0737e+00, 1.9993e-01, 0.0),
    10: (-30.0, -2.8313e-01, 2.3576e-01, -1.729e-01, 8.4747e-02, -1.9849e-02, 1.6399e-03, 0.0),
    11: (-5.0047, -2.3403e-01, 1.9375e-01, -1.2669e-01, 4.9336e-02, -1.0536e-02, 9.4108e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8913329B1/embodiment-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
