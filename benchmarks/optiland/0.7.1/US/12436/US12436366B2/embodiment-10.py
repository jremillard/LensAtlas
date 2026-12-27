"""US12436366B2/embodiment-10: camera lens, 5 elements, 14.5 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.5 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.952, None),  # 1: stop
    (3.3998, 1.718, (1.545, 56.1)),
    (-10.5518, 0.208, None),
    (-3.0012, 0.72, (1.642, 22.5)),
    (13.0792, 0.201, None),  # 5
    (2.6122, 0.614, (1.697, 16.3)),
    (3.8329, 0.465, None),
    (INF, 0.17, None),
    (73.3203, 0.626, (1.614, 26)),
    (-95.048, 0.963, None),  # 10
    (-25.9782, 0.35, (1.535, 56.3)),
    (42.9371, 1.744, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.506, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.134132, -2.8747164e-03, 3.8425385e-04, 1.2008757e-04, -2.8333182e-04, 1.4997972e-04, -4.3125285e-05, 7.0863271e-06, -6.2410911e-07, 2.2483814e-08),
    3: (3.59833, -8.7365634e-03, 2.0666946e-02, -5.6723661e-03, -3.5841497e-03, 2.9306149e-03, -8.9359647e-04, 1.4176225e-04, -1.1625279e-05, 3.9041384e-07),
    4: (-2.76878, 5.5544358e-02, -1.568785e-02, 8.5684186e-03, -8.2950658e-03, 4.3913421e-03, -1.2571513e-03, 2.0097868e-04, -1.698169e-05, 5.932317e-07),
    5: (34.4723, 9.715107e-02, -1.2446437e-01, 1.2507691e-01, -8.7063243e-02, 3.9264333e-02, -1.1178138e-02, 1.9330217e-03, -1.8529369e-04, 7.5497332e-06),
    6: (-0.607869, 2.2750383e-02, -9.1474921e-02, 8.6933317e-02, -4.4690548e-02, 1.1718372e-02, -5.7886457e-04, -4.5918701e-04, 1.0907774e-04, -7.7670512e-06),
    7: (2.46547, -2.2852527e-02, -2.4469792e-02, 6.8021359e-03, 2.2919071e-02, -2.765245e-02, 1.4786286e-02, -4.2886268e-03, 6.5973114e-04, -4.2563697e-05),
    9: (-90.0, -1.3175141e-02, 1.9048986e-02, -3.0245166e-02, 4.3469181e-02, -3.6322269e-02, 1.7765297e-02, -5.1090194e-03, 8.0537437e-04, -5.4027674e-05),
    10: (-90.0, -1.3765121e-03, 2.547703e-02, -2.7765239e-02, 3.0130325e-02, -2.1983703e-02, 9.8784126e-03, -2.6612161e-03, 3.9785511e-04, -2.554319e-05),
    11: (90.0, -4.045983e-02, 8.0512953e-03, 5.7483166e-03, -9.869307e-03, 6.2962536e-03, -2.2356774e-03, 4.526426e-04, -4.7388148e-05, 1.9176555e-06),
    12: (-90.0, -4.0500352e-02, 1.3066867e-02, -5.9604686e-03, 1.6577199e-03, -2.0916104e-04, -2.1917259e-05, 9.685835e-06, -7.4598195e-07, -1.8331002e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-10")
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
