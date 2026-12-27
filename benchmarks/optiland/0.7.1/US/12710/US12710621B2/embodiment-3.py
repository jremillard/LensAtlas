"""US12710621B2/embodiment-3: wide-angle lens, 4 elements, 1.97 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.97 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.121, None),  # 1: stop
    (0.7341, 0.294, (1.497, 81.6)),
    (1.861, 0.077, None),
    (INF, 0.092, None),
    (-8.3048, 0.14, (1.669, 19.5)),  # 5
    (-27.5668, 0.12, None),
    (-1.3049, 0.247, (1.544, 56)),
    (-0.7548, 0.175, None),
    (INF, 0.368, None),
    (1.7234, 0.25, (1.544, 56)),  # 10
    (0.6389, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, -4.8942811e-01, 2.605671e+01, -6.33588993e+02, 8.7117648e+03, -6.92456484e+04, 3.10969971e+05, -7.14140664e+05, 6.17527783e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.97273876e-01, 1.32693241e+01, -4.8172161e+02, 9.0853076e+03, -1.04016455e+05, 7.01564227e+05, -2.57006264e+06, 3.92949394e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.59661096e+00, 3.06330646e+01, -1.68684055e+03, 4.77527339e+04, -8.40116325e+05, 9.43241896e+06, -6.74395085e+07, 2.96077286e+08, -7.2399193e+08, 7.50660917e+08, 0.0, 0.0, 0.0),
    6: (0.0, -4.74725559e-01, -2.15298263e+01, 7.86761515e+02, -1.92472871e+04, 3.00933684e+05, -3.09313558e+06, 2.11654434e+07, -9.51909993e+07, 2.69448025e+08, -4.33639909e+08, 3.01403714e+08, 0.0, 0.0),
    7: (0.0, 2.85246828e-02, -1.65757445e+00, 2.63295616e+01, 5.57971869e+01, -4.67663225e+03, 5.96872787e+04, -3.7515066e+05, 1.32192415e+06, -2.66366411e+06, 2.87506621e+06, -1.29197382e+06, 0.0, 0.0),
    8: (-1.0, -7.78611401e-01, 2.37322082e+01, -4.7573701e+02, 6.18406759e+03, -5.2207971e+04, 2.99007215e+05, -1.17927482e+06, 3.22016737e+06, -6.06662214e+06, 7.73826325e+06, -6.38342201e+06, 3.07442972e+06, -6.56749587e+05),
    10: (-1.0, -2.35295736e+00, 4.8956582e+00, -6.06979111e+00, 3.78064381e-01, 1.57112885e+01, -3.32109992e+01, 3.79610888e+01, -2.81253717e+01, 1.41591562e+01, -4.84241272e+00, 1.08208842e+00, -1.42918943e-01, 8.47356154e-03),
    11: (-1.0, -2.83129426e+00, 8.27998382e+00, -2.035404e+01, 3.82613968e+01, -5.35493849e+01, 5.52644368e+01, -4.18240429e+01, 2.30164707e+01, -9.06208387e+00, 2.47740016e+00, -4.45166399e-01, 4.71354492e-02, -2.22196867e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
