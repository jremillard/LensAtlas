"""US12730281B2/embodiment-7: camera lens, 4 elements, 13.59 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 13.59 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.41, None),  # 1
    (8.9986, 1.141, (1.806, 40.7)),
    (-7.535, 0.602, None),
    (-6.054, 0.384, (1.544, 56)),
    (14.8172, 0.002, None),  # 5
    (INF, 0.03, None),  # 6: stop
    (11.4744, 0.388, (1.639, 23.5)),
    (2.7786, 0.474, None),
    (8.2797, 0.738, (1.534, 56)),
    (-6.1824, 0.013, None),  # 10
    (INF, 0.515, None),
    (INF, 14.24, (1.545, 56.1)),
    (INF, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.506, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (0.207768, -1.0252882e-03, 4.1994592e-04, -3.05408e-05, -2.2649943e-05, 6.7794273e-06, -7.4171483e-07, 3.1399375e-08, 0.0, 0.0, 0.0, 0.0),
    3: (2.51563, 2.4907168e-03, 2.6601919e-03, -1.2668207e-03, 3.0019906e-04, -3.9368444e-05, 2.7516611e-06, -7.8231074e-08, 0.0, 0.0, 0.0, 0.0),
    4: (-1.92393, -1.352828e-02, 1.7548121e-02, -1.9680518e-02, 1.355355e-02, -6.1211195e-03, 1.9332763e-03, -4.3330719e-04, 6.7383652e-05, -6.875346e-06, 4.1183637e-07, -1.0941382e-08),
    5: (-11.0036, -6.1750144e-02, 1.0976264e-01, -1.4294611e-01, 1.1271399e-01, -5.6552362e-02, 1.8828999e-02, -4.2252397e-03, 6.3228056e-04, -6.0372866e-05, 3.3126814e-06, -7.8946378e-08),
    7: (0.0, -1.0510462e-01, 1.4914892e-01, -1.404462e-01, 9.0642414e-02, -3.9379377e-02, 1.1372843e-02, -2.1491047e-03, 2.5560898e-04, -1.7392961e-05, 5.1678708e-07, 0.0),
    8: (-5.09057, -8.1292164e-02, 8.2930014e-02, -4.2455959e-02, 1.082618e-02, 4.2514203e-04, -1.3326084e-03, 4.5056067e-04, -7.2283674e-05, 5.600114e-06, -1.594528e-07, 0.0),
    9: (-7.79833, -2.65429e-02, -2.6751516e-03, 1.8534165e-02, -1.6407633e-02, 6.9831336e-03, -1.0980099e-03, -2.8499336e-04, 1.7236738e-04, -3.4495713e-05, 3.2188075e-06, -1.1645454e-07),
    10: (4.23848, 3.5269431e-03, -9.0620052e-03, 1.3233594e-02, -1.0740684e-02, 5.3777769e-03, -1.6747468e-03, 3.1517834e-04, -3.2627755e-05, 1.4240685e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-7")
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
