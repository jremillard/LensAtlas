"""US12693502B2/embodiment-6: wide-angle lens, 8 elements, 4.94 mm, f/2.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 4.94 / 2.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.5962, 0.825, (1.622, 56.7)),  # 1
    (3.7846, 2.356, None),
    (12.0825, 3.068, (1.755, 52.3)),
    (-17.6092, 0.586, None),
    (INF, 0.01, None),  # 5
    (3.9182, 0.553, (1.544, 56)),
    (6.9627, 0.507, None),
    (INF, 0.316, None),  # 8: stop
    (-22.3824, 0.215, (1.614, 25.6)),
    (4.8995, 0.03, None),  # 10
    (3.9118, 1.174, (1.544, 56)),
    (-6.1063, 0.646, None),
    (-7.7706, 0.331, (1.639, 23.5)),
    (-11.5555, 0.322, None),
    (3.4979, 0.817, (1.544, 56)),  # 15
    (5.6299, 1.354, None),
    (4.3857, 0.662, (1.566, 37.4)),
    (2.1068, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.488, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    6: (2.81201, -1.0837454e-02, 4.8161068e-03, -1.0635182e-02, 1.2811676e-02, -1.0001233e-02, 5.2131123e-03, -1.7931904e-03, 3.9525985e-04, -5.1458557e-05, 3.1116735e-06, 0.0, 0.0),
    7: (9.14296, -1.0380768e-02, -8.0605721e-03, 2.0653606e-02, -3.4172888e-02, 3.7765737e-02, -2.7615684e-02, 1.3329835e-02, -4.0820645e-03, 7.1816269e-04, -5.5034357e-05, 0.0, 0.0),
    9: (-69.1601, -2.892709e-02, 1.2875206e-02, -9.2439544e-02, 3.021146e-01, -5.6743698e-01, 6.6185042e-01, -4.8816357e-01, 2.2165646e-01, -5.656451e-02, 6.2080574e-03, 0.0, 0.0),
    10: (3.83785, -4.906371e-02, -1.0070386e-03, 3.5501344e-02, -4.7614162e-02, 3.1584209e-02, -1.0076151e-02, -2.0774499e-04, 1.334001e-03, -4.2382425e-04, 4.5347725e-05, 0.0, 0.0),
    11: (-16.986, 8.1152718e-04, -9.9100186e-03, 3.2421541e-02, -4.0117974e-02, 2.9395745e-02, -1.3908054e-02, 4.2933899e-03, -8.3575042e-04, 9.3132135e-05, -4.529347e-06, 0.0, 0.0),
    12: (1.81902, -1.516181e-02, -3.3695521e-03, 2.707133e-03, 6.660306e-04, -1.9149309e-03, 1.3581858e-03, -5.1806622e-04, 1.1249312e-04, -1.298687e-05, 6.1325126e-07, 0.0, 0.0),
    13: (0.848008, 2.2080675e-03, -3.7538494e-02, 2.310368e-02, -7.7889855e-03, 8.991454e-04, 5.7521452e-04, -3.4295729e-04, 8.4469341e-05, -1.032486e-05, 5.0683612e-07, 0.0, 0.0),
    14: (-72.0295, 2.3675445e-03, -4.3315187e-02, 3.3680756e-02, -1.9000256e-02, 9.7258446e-03, -4.2977398e-03, 1.4863091e-03, -3.7386976e-04, 6.4796226e-05, -7.2565497e-06, 4.6897948e-07, -1.3202182e-08),
    15: (0.0446735, -8.6619879e-03, -8.7642697e-03, 4.2567309e-03, -1.8111562e-03, 7.6554174e-04, -2.6479773e-04, 6.4576313e-05, -1.0623935e-05, 1.1475512e-06, -7.7413986e-08, 2.9331957e-09, -4.7254993e-11),
    16: (-2.55562, -2.6705345e-03, 7.8776723e-03, -7.8525798e-03, 3.6730441e-03, -1.063595e-03, 2.0816378e-04, -2.8508039e-05, 2.7489684e-06, -1.8335942e-07, 8.0612483e-09, -2.1015095e-10, 2.459155e-12),
    17: (-2.79053, -7.063793e-02, 1.3680283e-02, -2.6591423e-04, -9.9522695e-04, 3.8255851e-04, -7.5816467e-05, 9.3828228e-06, -7.6590806e-07, 4.1470629e-08, -1.439118e-09, 2.9060887e-11, -2.6017188e-13),
    18: (-1.07663, -8.1153758e-02, 2.2495103e-02, -4.9862815e-03, 8.09502e-04, -9.5169246e-05, 7.9475167e-06, -4.4456541e-07, 1.4073025e-08, -5.884673e-11, -1.3365488e-11, 4.6894775e-13, -5.2777804e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-6")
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
