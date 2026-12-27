"""US11703665B2/embodiment-4: wide-angle lens, 6 elements, 3.45 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.45 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.3867, 0.322, (1.545, 56.1)),  # 1
    (26.2054, 0.047, None),
    (INF, 0.12, None),  # 3: stop
    (17.7488, 0.386, (1.544, 56)),
    (-12.7078, -0.075, None),  # 5
    (INF, 0.364, None),
    (200.0, 0.315, (1.686, 18.4)),
    (11.5602, 0.448, None),
    (-2.6089, 0.781, (1.544, 56)),
    (-0.9866, 0.03, None),  # 10
    (6.9762, 0.395, (1.669, 19.5)),
    (2.5896, 0.343, None),
    (1.5035, 0.4, (1.566, 37.4)),
    (0.9315, 0.685, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.147211, -5.5258076e-02, -4.2715952e-02, 3.8377913e-02, -1.0389702e-01, 1.1493287e-01, -3.4706007e-02, 6.9677549e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -6.0956214e-02, -3.0887923e-02, -8.7117551e-01, 7.5568075e+00, -2.9641839e+01, 6.7253071e+01, -9.307152e+01, 7.7833362e+01, -3.6263219e+01, 7.2546388e+00, 0.0, 0.0),
    4: (17.163, -1.4512199e-02, -2.599672e-02, 1.5738616e-01, -1.5059147e-01, 7.316995e-02, 4.2601907e-03, 4.0477242e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-23.8724, -7.8819313e-02, -1.5817437e-01, 7.1515208e-01, -1.9453484e+00, 3.0592857e+00, -2.5841082e+00, 9.6773319e-01, -5.3851381e-02, 0.0, 0.0, 0.0, 0.0),
    7: (90.0005, -2.541886e-01, 2.3051354e-01, -1.363034e+00, 3.6108444e+00, -6.0651551e+00, 6.3017117e+00, -3.6343966e+00, 8.8954803e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-4.16449, -1.2028201e-01, 3.493833e-02, -1.759179e-01, 2.9538008e-01, -2.8254457e-01, 1.7308316e-01, -6.2990614e-02, 1.0026378e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.053374, -8.7608061e-02, 5.3285478e-01, -1.1392966e+00, 1.4627743e+00, -1.2366805e+00, 6.7265845e-01, -2.2360651e-01, 4.1131456e-02, -3.190663e-03, 0.0, 0.0, 0.0),
    10: (-1.99936, 2.0084974e-01, -5.3749065e-01, 7.5860979e-01, -7.0197957e-01, 3.4933593e-01, -6.1442711e-03, -1.001504e-01, 5.6799504e-02, -1.3369504e-02, 1.1809244e-03, 0.0, 0.0),
    11: (-0.680395, 3.068936e-01, -4.0499683e-01, 3.0771551e-01, -1.7847227e-01, 7.962719e-02, -2.6572912e-02, 6.2890706e-03, -9.8726713e-04, 9.368309e-05, -4.3702756e-06, 1.9281874e-08, 4.081515e-09),
    12: (-54.269, 3.3473596e-01, -4.0990577e-01, 2.8132606e-01, -1.3773106e-01, 4.932966e-02, -1.3021466e-02, 2.5281466e-03, -3.5457138e-04, 3.4678961e-05, -2.2291864e-06, 8.424722e-08, -1.4141049e-09),
    13: (-1.0, -2.1837713e-01, 1.0812266e-02, 3.0579969e-02, -1.5724254e-02, 4.487932e-03, -8.939695e-04, 1.3272258e-04, -1.4773966e-05, 1.1937463e-06, -6.556147e-08, 2.1720689e-09, -3.2593231e-11),
    14: (-1.0, -4.096675e-01, 2.4026473e-01, -1.243376e-01, 5.1031828e-02, -1.5121737e-02, 3.1488527e-03, -4.5966959e-04, 4.6786746e-05, -3.2521812e-06, 1.4710997e-07, -3.8991849e-09, 4.5884961e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11703665B2/embodiment-4")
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
