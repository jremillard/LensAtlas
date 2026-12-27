"""US12044829B2/embodiment-8: wide-angle lens, 7 elements, 4.8 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.8 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.8795, 0.388, (1.679, 18.4)),  # 1
    (-5.2791, 0.442, None),
    (INF, -0.422, None),  # 3: stop
    (2.0528, 0.489, (1.545, 56.1)),
    (2.9454, 0.535, None),  # 5
    (-191.2046, 0.474, (1.544, 56)),
    (-10.0538, -0.194, None),
    (INF, 0.262, None),
    (-103.2198, 0.643, (1.518, 63.5)),
    (-3.4677, 0.435, None),  # 10
    (-2.5509, 0.433, (1.679, 18.4)),
    (-4.3634, 0.493, None),
    (8.952, 0.854, (1.544, 56)),
    (-5.8659, 0.358, None),
    (4.3631, 0.7, (1.544, 56)),  # 15
    (1.4567, 0.7, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.448, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-39.0794, 3.02843312e-02, -7.67605305e-03, 3.89681736e-03, -1.30279701e-03, 2.60141972e-04, -2.24399209e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-42.2776, 4.10348444e-02, -1.61503953e-02, 1.39513267e-02, -7.17532406e-03, 2.0854477e-03, -2.49027114e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.598571, -1.9034446e-02, 3.23851431e-03, 1.09772931e-02, -1.16346924e-02, 6.07816167e-03, -1.47184195e-03, 1.66253684e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -5.15269303e-02, 3.98412295e-02, -2.60223382e-02, 1.26044818e-02, -3.381692e-03, 6.64794246e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.47062335e-02, 3.06305805e-03, -3.59615805e-02, 4.15614766e-02, -3.05352437e-02, 1.11430455e-02, -1.70993803e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.53463552e-02, -2.06447341e-02, 5.91459624e-02, -5.70645755e-02, 2.83767284e-02, -8.00803875e-03, 1.01265242e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -7.97415665e-02, 4.1759904e-03, 1.65291922e-02, 2.76979652e-03, -1.38124052e-02, 6.80397517e-03, -9.83599745e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.64340154e-02, -1.66628295e-02, 3.21655256e-02, -2.21237659e-02, 7.45033622e-03, -1.37988252e-03, 1.38012522e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -5.51775777e-02, -1.12662914e-02, 6.16384581e-02, -3.98651559e-02, 1.07292919e-02, -4.69387206e-04, -2.90223492e-04, 3.37443295e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -3.22144894e-02, -3.28412395e-02, 5.94570555e-02, -3.91953347e-02, 1.66725046e-02, -5.1246323e-03, 1.14046993e-03, -1.59898367e-04, 1.00387148e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 5.65271242e-02, -6.38557917e-02, 2.72441342e-02, 1.08024399e-03, -9.45987012e-03, 6.14076914e-03, -2.14654081e-03, 4.63806724e-04, -6.31907552e-05, 5.26928313e-06, -2.44991836e-07, 4.85332047e-09, 0.0),
    14: (0.0, 1.23598393e-01, -6.77636782e-02, 2.53685541e-02, -6.84555151e-03, 1.24889635e-03, -1.3088968e-04, 2.24295872e-06, 1.41920974e-06, -2.12104838e-07, 1.47412497e-08, -5.27945762e-10, 7.83470017e-12, 0.0),
    15: (0.0, -6.21704502e-02, -2.62585304e-03, 1.20845563e-02, -6.70980109e-03, 2.26859024e-03, -5.16292049e-04, 8.11277714e-05, -8.90300997e-06, 6.81046106e-07, -3.5599122e-08, 1.21202655e-09, -2.42146538e-11, 2.15287938e-13),
    16: (-4.00345, -5.10599907e-02, 1.79241115e-02, -5.1140205e-03, 1.11212739e-03, -1.78475311e-04, 2.04768967e-05, -1.63311061e-06, 8.79814689e-08, -3.07277096e-09, 6.4557328e-11, -6.95377438e-13, 2.43041596e-15, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044829B2/embodiment-8")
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
