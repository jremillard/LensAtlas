"""US12287532B2/embodiment-5: wide-angle lens, 6 elements, 2.64 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 2
EPD = 2.64 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.108, None),  # 1
    (INF, 0.087, None),  # 2: stop
    (197.3443, 0.273, (1.545, 56.1)),
    (-18.1884, 0.032, None),
    (INF, 0.107, None),  # 5
    (18.1316, 0.584, (1.544, 56)),
    (-1.6961, -0.22, None),
    (INF, 0.278, None),
    (-5.5799, 0.24, (1.669, 19.5)),
    (-100.0, 0.361, None),  # 10
    (-1.6578, 0.734, (1.544, 56)),
    (-0.8206, 0.03, None),
    (-3.3232, 0.285, (1.686, 18.4)),
    (-8.1794, 0.046, None),
    (0.7743, 0.323, (1.566, 37.4)),  # 15
    (0.5044, 0.9, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.373, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    3: (0.0, -1.90569782e-01, -1.28513771e-01, 6.56273023e-01, -3.36269648e+00, 7.11470129e+00, -6.06714021e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, -3.6024028e-01, -1.45260235e-01, 8.07438466e-02, 6.38722778e-01, -1.04952638e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.59644763e-01, -4.54866365e-01, 7.7449697e-01, -2.55564705e+00, 6.29471331e+00, -6.75874323e+00, 9.0001562e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-2.46333, 8.64058118e-02, -2.21032026e+00, 5.85099783e+00, -8.01546575e+00, 5.71604191e+00, -1.81713666e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-11.809, 1.50178159e-01, -2.33735478e+00, 5.86801951e+00, -7.23592247e+00, 4.97756299e+00, -2.28832363e+00, 8.19998757e-01, -1.58417854e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.66675069e-02, -6.40487492e-01, 1.44032967e+00, -1.51056694e+00, 8.18023238e-01, -2.23693078e-01, 2.4309445e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.71695, -2.49410115e-01, 3.14423151e-01, -8.37206615e-02, -1.03710982e-01, 1.10717516e-01, -3.86683325e-02, 4.47522748e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.67555, -2.5715651e-01, 5.37420315e-01, -1.10841175e+00, 1.46305879e+00, -1.15717738e+00, 5.23774147e-01, -1.2215965e-01, 1.12484309e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 6.5202763e-01, -8.80649792e-01, 1.04262643e+00, -1.4666169e+00, 2.00891182e+00, -2.1661205e+00, 1.72288928e+00, -9.99371495e-01, 4.19651818e-01, -1.25503805e-01, 2.59110559e-02, -3.49031674e-03, 2.74649108e-04, -9.53250351e-06),
    14: (-55.0577, 6.5198593e-01, -8.78368404e-01, 6.70104158e-01, -3.32270445e-01, 1.0634506e-01, -2.11958882e-02, 2.42197206e-03, -1.22489865e-04, -1.28832668e-06, 2.69843175e-07, 0.0, 0.0, 0.0, 0.0),
    15: (-4.80894, 1.60868895e-01, -3.83626898e-01, 3.62737272e-01, -2.40930335e-01, 1.08911194e-01, -3.18956519e-02, 5.90578602e-03, -6.6580394e-04, 4.16622583e-05, -1.10834298e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-3.0912, -9.12088197e-03, -8.20843503e-02, 6.80987702e-02, -3.24490477e-02, 1.02964556e-02, -2.18668404e-03, 3.02236743e-04, -2.59083505e-05, 1.24945142e-06, -2.59523729e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287532B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
