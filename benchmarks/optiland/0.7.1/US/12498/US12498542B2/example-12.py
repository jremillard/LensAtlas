"""US12498542B2/example-12: wide-angle lens, 11 elements, 10.19 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.19 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.2073, 2.664, (1.48749, 70.24)),  # 1
    (17.1999, 8.5252, None),
    (59.066, 1.0, (1.8208, 42.71)),
    (13.133, 0.8825, None),
    (10.2073, 4.0473, (1.95906, 17.47)),  # 5
    (8.7171, 3.5127, None),
    (-71.3117, 1.218, (1.62041, 60.29)),
    (35.8892, 0.2327, None),
    (18.3246, 4.8269, (1.85478, 24.8)),
    (12.9682, 3.3962, (1.57135, 52.95)),  # 10
    (-11.9103, 0.655, None),
    (INF, 0.4, None),  # 12: stop
    (12.5796, 3.8248, (1.95906, 17.47)),
    (9.2055, 2.6468, (1.7725, 49.6)),
    (15.1018, 0.7578, None),  # 15
    (-78.9453, 2.09, (1.88202, 37.22)),
    (-9.315, 0.6831, None),
    (-7.7849, 3.9113, (1.78472, 25.68)),
    (-27.5171, 3.2037, (1.603, 65.44)),
    (-11.3524, 12.7351, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.5856473, -4.524782e-05, 4.1600993e-04, 4.8883194e-04, -1.6431721e-04, 1.7432132e-05, -4.0757392e-07, -1.4804775e-08, -4.4795659e-09, 4.1628663e-10, -2.4263616e-11, 9.5695984e-12, -1.3293988e-12, 7.3053377e-14, -1.4578761e-15),
    4: (0.2578371, 9.3976928e-05, 1.2803454e-03, -4.7729574e-04, 3.9506482e-04, -1.4267565e-04, 2.3272093e-05, -1.5636892e-06, -2.471857e-08, 1.3590166e-08, -2.3120106e-09, 3.4381545e-10, -3.0271075e-11, 1.2890126e-12, -1.9275888e-14),
    7: (1.9672318, 4.97683e-05, -1.2027315e-04, -1.4137675e-04, 4.1545865e-05, -2.3010773e-06, -6.9121792e-07, -2.3862004e-08, 2.340871e-08, -1.6325887e-09, 2.5503729e-09, -9.4232406e-10, 1.319209e-10, -9.1078459e-12, 3.1280567e-13),
    8: (-3.5237451, -4.4857861e-05, -4.1476335e-05, -3.4459963e-04, 1.679357e-04, -2.8795535e-05, -2.9540302e-06, 1.6031016e-06, -5.2920135e-08, -3.8031548e-08, 4.3829876e-09, -6.6858688e-11, 4.1474721e-12, -7.6090211e-13, -4.5346997e-14),
    16: (5.5424169, -3.031219e-04, 4.830227e-04, -2.6900809e-04, 9.7801337e-05, -1.6451784e-05, -5.618814e-07, 6.2507775e-07, 1.214299e-08, -9.4849844e-09, -5.6910012e-09, 1.5023175e-09, -1.0821051e-10, 1.6543771e-11, -2.3973487e-12),
    17: (0.0333485, 1.451291e-04, -1.92664e-05, 2.0024157e-04, -1.1725771e-04, 3.9686665e-05, -5.9057962e-06, -1.9212824e-08, 1.0820753e-07, -9.0217895e-10, -8.2838271e-10, -3.6653929e-10, 7.597762e-11, -7.1436256e-13, -1.4432604e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-12")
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
