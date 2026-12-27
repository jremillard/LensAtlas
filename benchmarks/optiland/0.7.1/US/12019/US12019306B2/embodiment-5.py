"""US12019306B2/embodiment-5: wide-angle lens, 6 elements, 1.81 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.81 / 2.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.916, 0.69, (1.545, 56.1)),  # 1
    (230.4371, 0.901, None),
    (1.4535, 0.419, (1.614, 26)),
    (2.4533, 0.301, None),
    (INF, -0.02, None),  # 5: stop
    (4.0878, 0.732, (1.544, 56)),
    (-1.7714, -0.214, None),
    (INF, 0.258, None),
    (-3.7588, 0.32, (1.669, 19.5)),
    (16.3577, 0.44, None),  # 10
    (9.7207, 0.748, (1.544, 56)),
    (-0.9682, 0.035, None),
    (1.832, 0.37, (1.614, 26)),
    (0.668, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (-12.5327, 8.69806412e-02, -4.45007189e-02, 1.77327006e-02, -5.21949687e-03, 1.08964883e-03, -1.55074934e-04, 1.42344368e-05, -7.58170595e-07, 1.77707388e-08, 0.0, 0.0, 0.0, 0.0),
    2: (-99.0, 2.86622706e-01, -2.02582039e-01, 1.48019662e-01, -8.48412896e-02, 3.03273918e-02, -5.53569802e-03, 5.25753836e-04, -1.77743543e-04, 4.03696795e-05, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.38431932e-02, 3.10262928e-01, -2.0371622e+00, 7.62269214e+00, -1.68486161e+01, 2.20827854e+01, -1.58141521e+01, 4.65970252e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.67507958e-01, -4.26938381e-01, 4.78242922e+00, -2.4640331e+01, 7.51443652e+01, -1.28957381e+02, 1.10663328e+02, -3.65152975e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-6.09314, 2.13462664e-02, 2.62836321e-01, -1.82583489e+00, 6.03092848e+00, -1.34220033e+01, 1.11192999e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.56994, -5.2900567e-01, 2.82393788e+00, -1.03038056e+01, 1.98469524e+01, -2.17477536e+01, 1.00567188e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.97723647e-01, 2.44955581e+00, -3.76704436e+00, -1.29020517e+01, 7.02617066e+01, -1.40962794e+02, 1.33031634e+02, -4.77010209e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (40.9607, -2.53495421e-01, 4.60660233e-01, -1.50078616e-01, -1.27957871e+00, 3.03577291e+00, -3.26171496e+00, 1.77527252e+00, -3.90478578e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, 7.84690926e-02, -9.42667017e-02, -7.23005526e-03, 1.0669706e-01, -1.05753116e-01, 5.2240449e-02, -1.43183373e-02, 1.97436022e-03, -9.64642237e-05, 0.0, 0.0, 0.0, 0.0),
    12: (-7.02093, 8.90534663e-02, -1.0422776e-01, 1.29429685e-01, -2.51457103e-01, 3.09614783e-01, -2.11909804e-01, 8.65152815e-02, -2.18522509e-02, 3.37026535e-03, -2.92178843e-04, 1.09455018e-05, 0.0, 0.0),
    13: (-0.617918, -2.62387602e-01, 1.86931875e-01, -1.75385554e-01, 7.83299361e-02, 1.41679142e-02, -3.32858631e-02, 1.78044696e-02, -5.36311018e-03, 1.03132959e-03, -1.29626107e-04, 1.03509545e-05, -4.77914125e-07, 9.7310985e-09),
    14: (-4.79872, -1.20466118e-01, 1.3492125e-01, -1.66223932e-01, 1.43207803e-01, -8.47229204e-02, 3.54241217e-02, -1.06519907e-02, 2.31222305e-03, -3.58850467e-04, 3.87801641e-05, -2.7670399e-06, 1.16937297e-07, -2.212142e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-5")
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
