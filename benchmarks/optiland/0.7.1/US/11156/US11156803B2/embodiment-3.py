"""US11156803B2/embodiment-3: miniature camera lens, 6 elements, 4.37 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 4.37 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.398, None),  # 1: stop
    (1.813, 0.799, (1.545, 56.1)),
    (-139.238, 0.035, None),
    (-87.051, 0.18, (1.639, 23.5)),
    (3.996, 0.301, None),  # 5
    (INF, 0.143, None),
    (-200.0, 0.413, (1.566, 37.4)),
    (7.745, 0.087, None),
    (1.89, 0.22, (1.566, 37.4)),
    (2.571, 0.54, None),  # 10
    (4.398, 0.524, (1.544, 56)),
    (-8.087, 1.024, None),
    (-2.395, 0.396, (1.544, 56)),
    (5.086, 0.2, None),
    (INF, 0.08, (1.517, 64.2)),  # 15
    (INF, 0.261, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.2978, 4.3721e-02, 1.4798e-02, -2.7612e-02, 2.2592e-02, -6.6323e-03, -7.7722e-04, 0.0, 0.0, 0.0),
    3: (-90.0, -6.5599e-03, -1.3868e-03, 4.4504e-02, -3.6649e-02, -1.086e-02, 9.4851e-03, 0.0, 0.0, 0.0),
    4: (-49.875, 4.9958e-03, 4.8646e-02, -5.6024e-02, 9.4239e-02, -9.6415e-02, 3.2027e-02, 0.0, 0.0, 0.0),
    5: (4.9374, 3.0207e-02, -2.101e-02, 1.0337e-01, -1.3588e-01, 9.213e-02, -2.3896e-02, 0.0, 0.0, 0.0),
    7: (-90.0, -1.1787e-02, -8.2239e-02, 9.1748e-02, -8.1189e-02, 3.6726e-02, -4.999e-03, 0.0, 0.0, 0.0),
    8: (0.0, -2.1989e-01, 3.3978e-01, -4.4244e-01, 2.6897e-01, -5.7805e-02, -1.3219e-02, 6.2351e-03, 0.0, 0.0),
    9: (0.50501, -4.0983e-01, 5.173e-01, -4.513e-01, 1.8629e-01, -9.7951e-03, -2.9645e-02, 1.444e-02, -2.4477e-03, 0.0),
    10: (-4.6588, -2.0278e-01, 1.5731e-01, 4.7583e-02, -1.861e-01, 1.4516e-01, -5.4759e-02, 1.0375e-02, -7.9082e-04, 0.0),
    11: (-1.9552, -2.3522e-02, -3.0089e-02, 3.5741e-02, -2.5405e-02, 1.2163e-02, -4.0927e-03, 8.8298e-04, -1.0432e-04, 5.0304e-06),
    12: (-33.225, 2.206e-02, -2.4948e-02, 1.0674e-02, 2.0189e-03, -3.748e-03, 1.4855e-03, -2.8583e-04, 2.7811e-05, -1.0972e-06),
    13: (-0.8592, -7.6264e-02, 2.959e-02, 1.2419e-03, -2.5763e-03, 6.7977e-04, -9.4127e-05, 7.633e-06, -3.4413e-07, 6.6835e-09),
    14: (-76.687, -4.4965e-02, 1.0178e-02, -1.1217e-03, 1.3585e-04, -6.4012e-05, 1.5298e-05, -1.7026e-06, 9.1637e-08, -1.9521e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11156803B2/embodiment-3")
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
