"""US9588320B1/embodiment-6: wide-angle lens, 6 elements, 3.361 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.361 / 2
HALF_FIELD = 70.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.44003587, 0.804, (1.639, 44.87)),  # 1
    (4.254861863, 1.908, None),
    (7.545155267, 0.593, (1.565, 58)),
    (2.844907775, 1.438, None),
    (9.452773017, 6.341, (2.003, 19.32)),  # 5
    (7.944762107, 0.72, None),
    (INF, 0.166, None),  # 7: stop
    (9.423215068, 1.693, (1.565, 58)),
    (-5.458243499, 1.313, None),
    (5.485715271, 3.292, (1.565, 58)),  # 10
    (-9.021683561, 0.467, None),
    (-6.368176615, 1.243, (1.65, 21.4)),
    (-16.28351201, 1.0, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 3.172, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.79465, -4.528088e-04, -5.915167e-05, -1.949259e-06, 7.900999e-08),
    4: (-0.440478, -8.154164e-04, -1.385958e-04, -1.259808e-05, -2.641008e-07),
    8: (-2.400412, 1.65131e-04, 7.65864e-06, -3.691581e-05, 2.661256e-06),
    9: (0.260724, -3.954209e-04, -2.538394e-05, -4.681239e-07, -1.286066e-06),
    10: (-0.4565427, -2.752755e-04, 1.079948e-06, -1.198336e-07, -1.261169e-07),
    11: (1.157969, -6.203715e-04, -5.138398e-05, 2.109533e-06, 5.216046e-08),
    12: (-0.07027494, 1.587615e-05, -2.99484e-05, -2.669175e-06, 3.710368e-07),
    13: (-50.0, 1.650655e-03, 1.048286e-04, -2.594832e-06, -1.231386e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588320B1/embodiment-6")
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
