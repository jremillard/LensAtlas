"""US10816759B2/example-3: camera lens, 5 elements, 5.66 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.66 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.99, 2.7595, (1.651, 56.24)),  # 1
    (3.6532, 4.1086, None),
    (22.0301, 4.3424, (1.83481, 42.72)),
    (-7.3388, 1.0927, None),
    (INF, 1.365, None),  # 5: stop
    (-3.7526, 0.7501, (1.63367, 23.82)),
    (4.8091, 0.4002, None),
    (4.7339, 2.1, (1.53112, 55.3)),
    (-3.819, 0.2, None),
    (8.8446, 2.2162, (1.6993, 51.11)),  # 10
    (77.4201, 4.9403, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    6: (1.8409878, -9.1703722e-04, -1.9376229e-02, 9.0887541e-03, 8.0889028e-03, -4.3817221e-03, -7.4314296e-04, 4.6909964e-04),
    7: (-5.5088224, -3.1850805e-02, -7.2724912e-03, 1.2629474e-02, 7.9050198e-04, -2.2165421e-03, -1.6387262e-05, 1.4078055e-04),
    8: (-5.8289277, -1.6137484e-02, 0.0, 2.2691205e-03, 0.0, -1.4816108e-04, 0.0, 0.0),
    9: (-0.88505849, 2.1437873e-04, 0.0, -3.3032942e-04, 0.0, 3.0806623e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816759B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
