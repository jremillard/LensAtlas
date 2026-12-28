"""US9482847B1/embodiment-5: miniature camera lens, 6 elements, 4.581 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.581 / 1.6
HALF_FIELD = 40.0102

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.081, None),  # 1: stop
    (3.499376378, 0.444, (1.565, 58)),
    (4.757120049, 0.168, None),
    (2.623658293, 0.382, (1.565, 58)),
    (4.389772121, 0.745, None),  # 5
    (-2.564491183, 0.2, (1.65, 21.4)),
    (-7.158178111, 0.109, None),
    (5.473933456, 2.037, (1.565, 58)),
    (-5.489489464, 0.552, None),
    (4.901329793, 0.6, (1.565, 58)),  # 10
    (-2.2449013, 0.387, None),
    (-6.445227323, 0.329, (1.565, 54.5)),
    (1.584949414, 0.8, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-9.113506, 2.484823e-02, 1.785829e-03, -2.121721e-03, 9.888503e-04, 0.0, 0.0),
    3: (-47.61575, -1.352229e-02, 1.017461e-02, -4.104217e-03, 1.292678e-03, 0.0, 0.0),
    4: (-10.08016, -2.715606e-02, -1.057994e-02, 1.706788e-03, 1.05359e-04, 0.0, 0.0),
    5: (-1.779355, -4.099484e-02, -1.426677e-02, 3.130747e-03, -1.899803e-04, 0.0, 0.0),
    6: (1.374078, 2.918247e-02, -1.140996e-02, 3.955878e-04, 6.913888e-04, 0.0, 0.0),
    7: (4.19442, 4.107079e-03, 8.473168e-04, -3.69577e-04, -8.118599e-05, 0.0, 0.0),
    8: (-48.78171, -1.593733e-03, -8.583683e-04, 1.140457e-04, -6.095099e-05, 0.0, 0.0),
    9: (2.437829, -2.399365e-02, 1.512214e-03, 2.334632e-04, -4.269855e-05, 0.0, 0.0),
    10: (-4.851063, -2.030353e-02, -1.180703e-03, 7.928203e-05, 4.69609e-06, -1.521401e-06, -1.92662e-07),
    11: (-9.407283, 4.673111e-03, -4.890927e-04, -5.233743e-05, -3.6365e-06, 1.194311e-07, 9.812453e-08),
    12: (0.2671189, 8.915345e-04, 4.430363e-04, -4.885985e-06, -1.037807e-06, -2.60696e-09, -5.74474e-09),
    13: (-5.024131, -7.749425e-03, 3.203477e-04, 5.861416e-06, -1.875554e-06, -2.20388e-08, 2.00387e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9482847B1/embodiment-5")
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
