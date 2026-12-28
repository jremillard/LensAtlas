"""US9753259B2/embodiment-4: wide-angle lens, 6 elements, 2.46 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.46 / 1.6
HALF_FIELD = 70.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (561.8807, 1.781331, (1.497, 81.61)),  # 1
    (7.47121, 1.351266, None),
    (11.11563, 2.699904, (1.565, 54.5)),
    (2.78934, 3.099904, None),
    (13.82223, 9.974673, (2.00272, 19.32)),  # 5
    (11.10334, 0.28217, None),
    (INF, 0.05, None),  # 7: stop
    (6.91461, 1.422216, (1.565, 58)),
    (-9.34498, 0.05, None),
    (5.71659, 2.221029, (1.497, 81.61)),  # 10
    (-11.3103, 2.649626, None),
    (13.86023, 3.038935, (1.65, 21.4)),
    (42.57531, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.028959, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.895753, -6.872493e-04, -5.713381e-05, -4.922138e-07, 4.37928e-08),
    4: (-1.5305419, -5.196963e-04, -9.126514e-05, 7.401893e-06, -1.324272e-06),
    8: (0.287252, 4.118629e-04, -1.136292e-05, -2.276806e-06, 9.598033e-08),
    9: (-1.07238133, 8.346616e-05, 3.769059e-06, -9.982125e-07, 7.401288e-08),
    10: (-2.102549, -3.694356e-04, -6.297694e-05, 2.259523e-06, -4.631574e-07),
    11: (-1.03507269, -3.892551e-04, 4.799095e-05, 8.167494e-06, -3.644669e-07),
    12: (-0.91842196, 2.276216e-03, 1.211605e-04, -4.236754e-07, 3.715526e-07),
    13: (-17.79229, 1.527674e-03, 6.710888e-05, -4.237391e-06, 4.259586e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753259B2/embodiment-4")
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
