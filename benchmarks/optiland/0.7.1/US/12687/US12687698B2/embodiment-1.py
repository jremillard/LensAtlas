"""US12687698B2/embodiment-1: miniature camera lens, 8 elements, 1.4 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1.4 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.01, 1.6, (1.804, 46.6)),  # 1
    (3.2248, 2.134, None),
    (10.7731, 0.639, (1.487, 70.4)),
    (2.1769, 2.485, None),
    (-1.8051, 0.419, (1.544, 56)),  # 5
    (-1.821, 0.0, None),
    (INF, 0.05, None),
    (3.3535, 1.292, (1.786, 43.9)),
    (-17.5864, 1.062, None),
    (INF, 0.024, None),  # 10: stop
    (12.9232, 0.213, (1.669, 19.5)),
    (1.977, 0.029, (1.485, 53.2)),
    (1.948, 1.053, (1.544, 56)),
    (-1.6793, -0.37, None),
    (INF, 0.4, None),  # 15
    (-12.1175, 0.243, (1.65, 21.8)),
    (5.7032, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-1.52051, 2.5720551e-06, -8.4874679e-07, 4.5128944e-08, -3.7717658e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.0517394, -6.8846386e-04, -1.7351068e-05, 2.2480013e-05, -1.5069268e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (9.65714, 4.1117557e-03, 1.6845227e-03, -5.4144218e-04, 4.294913e-05, -1.2040191e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0078794, 9.9331404e-03, 2.6030111e-03, 8.7381891e-04, -6.1303832e-04, 5.4100608e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-3.53503, -8.0037815e-02, 7.8711993e-02, -5.9313811e-02, 3.5631269e-02, -1.6299105e-02, 5.7049115e-03, -1.4812283e-03, 2.6500344e-04, -2.8634824e-05, 1.3896496e-06, 0.0),
    6: (-4.60825, -5.8136035e-02, 4.9340252e-02, -3.5966194e-02, 2.2559688e-02, -1.126518e-02, 4.4920143e-03, -1.3791883e-03, 3.0460495e-04, -4.4277624e-05, 3.7097372e-06, -1.3345996e-07),
    8: (0.0, 2.1115319e-02, -1.7223569e-02, 8.5949677e-03, -2.7043089e-03, 4.9484965e-04, -4.2016153e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.8802283e-03, 3.5788866e-03, -2.1110446e-03, 8.4809748e-04, -2.0115387e-04, 1.6380679e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-88.3316, -3.3273603e-03, -3.2096406e-02, 5.6770839e-02, -6.7619615e-02, 2.5997924e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-28.3295, 5.4613651e-01, -1.9339713e+00, 4.6963411e+00, -6.1704e+00, 2.882089e+00, 2.4296083e+00, -3.651767e+00, 1.4638516e+00, -1.4436461e-01, 0.0, 0.0),
    13: (0.612533, 3.223565e-01, -2.4862798e+00, 6.8488847e+00, -8.6167385e+00, 3.6997987e+00, 1.0573497e+00, 6.9354688e-01, -2.7282091e+00, 1.1686377e+00, 0.0, 0.0),
    14: (-16.2184, -3.4259633e-01, 8.782386e-01, -2.2214597e+00, 4.0579121e+00, -5.0912308e+00, 4.1495474e+00, -2.0509571e+00, 5.323601e-01, -4.8664287e-02, 0.0, 0.0),
    16: (8.96595, -1.7368377e-01, 8.200803e-02, 3.7061159e-01, -2.6903157e+00, 7.8435005e+00, -1.3699744e+01, 1.5460371e+01, -1.1430179e+01, 5.379442e+00, -1.4730512e+00, 1.8073467e-01),
    17: (-54.1224, -1.8860777e-01, 1.6703978e-01, -5.7464353e-02, -4.4245958e-01, 1.2300744e+00, -1.7289847e+00, 1.5084044e+00, -8.4566465e-01, 2.9690716e-01, -5.9434314e-02, 5.1731513e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-1")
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
