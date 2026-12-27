"""US11774728B2/embodiment-1: wide-angle lens, 7 elements, 3.8 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.8 / 1.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.9905, 0.373, (1.545, 56.1)),  # 1
    (-2.9965, 0.793, None),
    (INF, -0.339, None),  # 3: stop
    (2.0758, 0.428, (1.562, 44.6)),
    (3.3973, 0.299, None),  # 5
    (9.4726, 0.22, (1.686, 18.4)),
    (5.1587, 0.055, None),
    (INF, -0.018, None),
    (10.8792, 0.654, (1.544, 56)),
    (-3.9651, 0.224, None),  # 10
    (222.7171, 0.23, (1.686, 18.4)),
    (-172.4138, 0.587, None),
    (-2.1774, 0.615, (1.544, 56)),
    (-1.1555, 0.26, None),
    (3.3192, 0.5, (1.544, 56)),  # 15
    (1.0412, 0.8, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.394, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (0.0, 8.23603715e-02, -1.99245487e-02, 5.53644497e-03, -1.13142157e-03, 1.61863376e-04, -1.29348377e-05, 4.18281437e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.643283, 1.21474058e-01, -4.59830887e-02, 2.38165306e-02, -9.14256928e-03, 2.34410026e-03, -3.28870226e-04, 1.85843103e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.04083, 4.30904501e-02, -5.22825749e-02, 5.60931236e-02, -3.67989207e-02, 1.19153382e-02, 7.05255269e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 1.52077985e-02, -2.42395376e-02, 7.27986259e-02, -7.48039815e-02, 3.42717674e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -7.78386148e-02, 8.63568235e-03, -1.52856685e-01, 4.11931635e-01, -5.51913311e-01, 3.62920637e-01, -9.37544772e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -3.3686404e-02, -2.8869681e-02, -6.53059452e-02, 1.09504302e-01, -6.08945294e-02, 1.18114186e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.66158658e-02, 1.80115689e-04, -1.25313207e-01, 1.59926421e-01, -7.46335653e-02, 9.65354389e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -8.65190246e-02, -5.16631443e-03, 8.97724136e-02, -1.73100935e-01, 1.59165376e-01, -7.09397117e-02, 1.17175571e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (90.0, -1.48203126e-01, -1.07760597e-01, 2.08960129e-01, -2.30259515e-01, 1.10415622e-01, -1.03402821e-02, -3.23564595e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (90.0, -6.17765424e-02, -1.48711095e-01, 3.40962038e-01, -4.60477262e-01, 4.03335584e-01, -2.32215007e-01, 8.33599779e-02, -1.61013081e-02, 1.23067675e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 1.50459425e-02, -8.62525646e-02, 3.38853699e-02, 6.70983578e-02, -7.27817814e-02, 2.89026208e-02, -5.09606834e-03, 3.30566609e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.919789, 8.27771843e-02, -1.65080592e-01, 1.77610229e-01, -1.29141722e-01, 6.40934576e-02, -1.47309051e-02, -1.61530414e-03, 1.83990285e-03, -4.54147726e-04, 5.06210377e-05, -2.20189714e-06, 0.0, 0.0, 0.0),
    15: (0.0, -2.04653652e-01, -1.16541085e-02, 1.45028225e-01, -1.39114826e-01, 7.4657465e-02, -2.65731557e-02, 6.66013944e-03, -1.20545471e-03, 1.58647419e-04, -1.50639469e-05, 1.0066594e-06, -4.49654762e-08, 1.20632035e-09, -1.47110368e-11),
    16: (-1.00111, -3.99729808e-01, 2.9504647e-01, -1.80054145e-01, 8.50700991e-02, -3.02971923e-02, 8.02928627e-03, -1.57552916e-03, 2.27986908e-04, -2.41369912e-05, 1.83984454e-06, -9.80118611e-08, 3.45503579e-09, -7.22762242e-11, 6.78275644e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11774728B2/embodiment-1")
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
