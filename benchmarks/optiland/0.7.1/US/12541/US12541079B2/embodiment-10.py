"""US12541079B2/embodiment-10: miniature camera lens, 3 elements, 1.14 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.14 / 1.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (0.9194, 0.341, (1.73, 35)),
    (-7.4337, 0.02, None),
    (INF, 0.3, None),
    (-0.2815, 0.16, (1.717, 27.8)),  # 5
    (-0.2849, 0.03, None),
    (-67.5976, 0.509, (1.717, 27.8)),
    (1.9826, 0.09, None),
    (INF, 0.15, (1.508, 64.2)),
    (INF, 0.15, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-2.10611, 1.5813184e-02, -2.7870971e+00, -1.1550682e+01, 3.6784495e+02, -4.8368131e+03, 2.534324e+04, -5.1426553e+04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-90.0, -9.7069846e-01, -5.1956669e+00, 3.3399611e+01, -2.1026108e+02, 7.0294379e+02, -5.7756859e+02, -1.8773211e+03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.05465, 4.9884942e+00, -6.9660586e+01, 2.306518e+03, -4.0231951e+04, 4.6909585e+05, -3.8954632e+06, 2.2517327e+07, -8.4872262e+07, 1.8551136e+08, -1.7721625e+08, 0.0, 0.0, 0.0, 0.0),
    6: (-8.37106, -1.2183665e+01, 3.1991442e+02, -6.705216e+03, 1.11792e+05, -1.267406e+06, 9.4522773e+06, -4.5170141e+07, 1.3082229e+08, -2.0272779e+08, 1.206575e+08, 0.0, 0.0, 0.0, 0.0),
    7: (90.0, 2.0062981e+01, -7.3691093e+02, 1.9213516e+04, -3.6349728e+05, 5.0179568e+06, -5.0823405e+07, 3.7915481e+08, -2.0839209e+09, 8.3895898e+09, -2.4376157e+10, 4.9657236e+10, -6.7191731e+10, 5.4178261e+10, -1.9683987e+10),
    8: (0.592175, -1.2437819e-01, -6.7446842e+01, 2.1374943e+03, -3.8465254e+04, 4.5135691e+05, -3.6511474e+06, 2.096302e+07, -8.6635314e+07, 2.582495e+08, -5.4959212e+08, 8.1342905e+08, -7.9460327e+08, 4.6013928e+08, -1.1953329e+08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12541079B2/embodiment-10")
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
