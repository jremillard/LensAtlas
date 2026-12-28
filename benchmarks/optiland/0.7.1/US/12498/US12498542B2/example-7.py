"""US12498542B2/example-7: wide-angle lens, 11 elements, 10.35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.35 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (85.3519, 2.5054, (1.48749, 70.24)),  # 1
    (12.7455, 2.8901, None),
    (80.5176, 1.0, (1.4971, 81.56)),
    (12.3799, 0.9344, None),
    (9.4369, 3.316, (1.95906, 17.47)),  # 5
    (7.6656, 3.4268, None),
    (-388.5324, 1.1586, (1.80139, 45.45)),
    (28.4099, 0.0112, None),
    (16.2659, 3.4494, (1.963, 24.11)),
    (13.2441, 3.1318, (1.58313, 59.37)),  # 10
    (-12.1906, 0.8656, None),
    (INF, 0.5758, None),  # 12: stop
    (12.4406, 1.9703, (1.95906, 17.47)),
    (10.1884, 1.041, (1.72916, 54.68)),
    (13.6121, 0.9795, None),  # 15
    (-41.5731, 1.7371, (1.854, 40.38)),
    (-9.7858, 0.7083, None),
    (-8.5268, 0.9428, (1.6398, 34.47)),
    (52.8623, 4.12, (1.72916, 54.68)),
    (-11.2981, 15.0971, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.3265333, 5.1277252e-04, 4.1633686e-04, 4.8922666e-04, -1.6621279e-04, 1.7648142e-05, -4.0808611e-07, -1.5266966e-08, -4.5023036e-09, 4.1674819e-10, -2.4541958e-11, 9.5817533e-12, -1.3236874e-12, 7.3191914e-14, -1.4994503e-15),
    4: (0.4313127, 5.7906928e-04, 1.3988034e-03, -4.9328584e-04, 3.9284007e-04, -1.4239558e-04, 2.3365991e-05, -1.5783639e-06, -2.3194605e-08, 1.3450329e-08, -2.3173469e-09, 3.4362469e-10, -3.0226516e-11, 1.2880826e-12, -1.6932332e-14),
    7: (2.1421118, 1.4894419e-04, -2.5970119e-04, -3.3211712e-05, 1.3440429e-05, -1.1487541e-06, -6.0229595e-07, 1.2028733e-08, 3.0502874e-08, -3.6034348e-09, 2.1081754e-09, -8.9100788e-10, 1.3704273e-10, -7.5824803e-12, 3.9737915e-14),
    8: (-3.2874784, -2.0092821e-04, 2.5683399e-04, -4.0901258e-04, 1.7473296e-04, -2.9377087e-05, -3.130716e-06, 1.6093121e-06, -5.0412724e-08, -3.7776791e-08, 4.8571198e-09, -8.9484055e-11, -1.2174811e-11, -1.3506176e-12, 2.7258135e-13),
    16: (5.7748717, -1.5940921e-04, 5.795499e-04, -2.7551686e-04, 1.0525612e-04, -1.7228186e-05, -5.9210935e-07, 6.2018007e-07, 9.1355228e-09, -9.5822342e-09, -5.4752015e-09, 1.525307e-09, -1.0680307e-10, 1.573406e-11, -2.8328714e-12),
    17: (0.2090548, 3.6162477e-04, -2.1878011e-05, 2.3131922e-04, -1.1502163e-04, 3.8646394e-05, -5.9195514e-06, 6.4701071e-09, 1.0911851e-07, -1.2203809e-09, -7.9839053e-10, -3.4392065e-10, 8.0835631e-11, -1.810847e-12, -4.2178007e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
