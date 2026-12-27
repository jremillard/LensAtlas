"""US12429670B2/embodiment-8: wide-angle lens, 5 elements, 0.8 mm, f/1.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.8 / 1.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.2107, 0.35, (1.535, 56)),  # 1
    (-9.901, 0.867, None),
    (INF, 0.088, None),  # 3: stop
    (-4.4558, 0.655, (1.826, 32.3)),
    (-6.8114, 0.053, None),  # 5
    (INF, 0.05, None),
    (1.5308, 0.489, (1.634, 20.4)),
    (-2.393, 0.182, None),
    (-0.6744, 0.802, (1.535, 56)),
    (-1.0157, 0.07, None),  # 10
    (1.5174, 1.156, (1.616, 23.5)),
    (-6.5482, 0.332, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.277, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-14.8953, 3.8234958e-01, -4.6965601e-01, 4.2827755e-01, -2.7859556e-01, 1.2560666e-01, -3.8278121e-02, 7.5106754e-03, -8.5442881e-04, 4.273245e-05, 0.0, 0.0),
    2: (-82.8311, 1.2001101e+00, -2.3708439e+00, 4.4427198e+00, -7.1670986e+00, 9.3606506e+00, -9.2165478e+00, 6.0704166e+00, -2.3011999e+00, 3.7478255e-01, 0.0, 0.0),
    4: (-15.2726, -2.4045062e-01, 1.9270134e+00, -3.3714616e+01, 3.422594e+02, -2.0757037e+03, 7.415419e+03, -1.4495389e+04, 1.2073638e+04, 0.0, 0.0, 0.0),
    5: (-66.8038, -6.6378888e-01, 1.101842e+00, -3.0608246e+00, 1.1346914e+01, -2.7094961e+01, 3.7779981e+01, -2.9093967e+01, 9.7336478e+00, 0.0, 0.0, 0.0),
    7: (0.0339741, -6.0251304e-01, 1.3911157e+00, -8.091402e+00, 2.411635e+01, -3.8785623e+01, 3.6979431e+01, -2.1075376e+01, 6.6522267e+00, -8.9494731e-01, 0.0, 0.0),
    8: (-87.621, -1.575562e-01, 4.297267e+00, -1.8311284e+01, 4.2002914e+01, -6.2337245e+01, 6.2433906e+01, -4.2089634e+01, 1.8463781e+01, -4.8046415e+00, 5.6607644e-01, 0.0),
    9: (-1.00767, 1.2887899e+00, -2.9726331e-01, 2.3466357e-01, -6.9326711e+00, 1.962367e+01, -2.7109363e+01, 2.1897437e+01, -1.0551026e+01, 2.8201125e+00, -3.2295401e-01, 0.0),
    10: (-0.975116, 4.1220641e-01, -1.0390821e+00, 2.9031659e+00, -5.9963472e+00, 8.2710997e+00, -7.2540441e+00, 3.9465537e+00, -1.2805212e+00, 2.2510675e-01, -1.6326803e-02, 0.0),
    11: (-0.198182, 1.2226786e-01, -9.1513157e-01, 2.3199625e+00, -3.8638675e+00, 4.3139079e+00, -3.2808479e+00, 1.7030262e+00, -5.9285949e-01, 1.3201459e-01, -1.6920896e-02, 9.4324952e-04),
    12: (-4.93623, -1.5584261e-01, 3.1477301e-01, -2.8562693e-01, -6.5308964e-02, 4.5020426e-01, -5.2914135e-01, 3.4262613e-01, -1.3709374e-01, 3.3722686e-02, -4.6765541e-03, 2.7958987e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-8")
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
