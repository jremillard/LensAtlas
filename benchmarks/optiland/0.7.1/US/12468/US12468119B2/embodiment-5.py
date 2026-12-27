"""US12468119B2/embodiment-5: miniature camera lens, 5 elements, 2.98 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.98 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (2.0354, 0.665, (1.545, 56.1)),
    (9.5943, 0.17, None),
    (INF, 0.104, None),
    (4.6195, 0.235, (1.686, 18.4)),  # 5
    (3.6946, 0.201, None),
    (-3.8388, 0.608, (1.566, 37.4)),
    (-5.3645, 0.094, None),
    (1.2924, 0.416, (1.639, 23.5)),
    (1.7875, 0.297, None),  # 10
    (0.9463, 0.39, (1.587, 28.3)),
    (0.7413, 0.633, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (1.80746, -4.400855658e-02, -1.030806292e-01, 5.995944971e-01, -2.260031102e+00, 3.765324758e+00, -2.400036803e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (45.9847, -1.178366626e-01, -8.75627059e-03, -4.504577889e-01, 1.852591068e+00, -4.478751912e+00, 5.422907866e+00, -2.611148993e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-11.9216, -1.665507625e-01, -5.383471009e-01, 1.178063997e+00, -2.913091952e+00, 3.660237831e+00, -1.863027928e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-12.131, 1.913340502e-02, -6.906184075e-01, 2.067037164e+00, -4.943961021e+00, 7.91638441e+00, -7.958962229e+00, 4.630840107e+00, -1.195464524e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.78211, 1.708167056e-01, -8.798217778e-01, 4.6524193e+00, -1.650090659e+01, 3.874086736e+01, -6.014660513e+01, 6.044106287e+01, -3.744469347e+01, 1.294065653e+01, -1.905798258e+00, 0.0, 0.0, 0.0, 0.0),
    8: (-96.6533, -1.012192296e+00, 4.121147899e+00, -1.419451559e+01, 3.127153092e+01, -4.32939524e+01, 3.636292868e+01, -1.597657428e+01, 1.106271319e+00, 1.872830548e+00, -5.398778763e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-20.7942, -2.735833479e-02, 1.454827903e+00, -6.709455541e+00, 1.901963235e+01, -4.470291227e+01, 8.484014979e+01, -1.201436491e+02, 1.212515616e+02, -8.495392197e+01, 4.011444262e+01, -1.212286115e+01, 2.110451923e+00, -1.605854154e-01, 0.0),
    10: (-0.218772, -8.76884121e-01, 4.042348245e+00, -9.832609797e+00, 1.308335682e+01, -8.688772163e+00, -8.951123225e-01, 7.805479582e+00, -8.215779445e+00, 4.932825059e+00, -1.931706932e+00, 5.029212971e-01, -8.424473466e-02, 8.237179522e-03, -3.57813533e-04),
    11: (-3.82812, -1.019356156e+00, 1.666944038e+00, -1.33243473e+00, -7.55673749e-01, 2.789967574e+00, -2.96911151e+00, 1.852028701e+00, -7.720055206e-01, 2.25071836e-01, -4.638400078e-02, 6.657633729e-03, -6.358166962e-04, 3.643410736e-05, -9.503284308e-07),
    12: (-2.04262, -9.928642049e-01, 2.022322008e+00, -3.131134129e+00, 3.51042159e+00, -2.886610051e+00, 1.757036543e+00, -7.919002155e-01, 2.634303647e-01, -6.422999322e-02, 1.131423952e-02, -1.400231889e-03, 1.154662121e-04, -5.696838414e-06, 1.272336608e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-5")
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
