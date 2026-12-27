"""US9507127B2/example-5: camera lens, 7 elements, 4.89 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.8808, 0.7999, (1.7725, 49.6)),  # 1
    (3.9724, 2.1179, None),
    (-133.6526, 2.7, (1.9229, 20.9)),
    (-10.1653, 0.2497, None),
    (33.3742, 3.55, (1.618, 63.3)),  # 5
    (-6.8191, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-9.0334, 0.9781, (1.9229, 18.9)),
    (12.9643, 0.6, None),
    (-132.8394, 3.0, (1.8061, 40.9)),  # 10
    (-6.8855, 0.1072, None),
    (7.7158, 3.6, (1.618, 63.3)),
    (-7.7157, 0.8801, None),
    (-5.5336, 0.8999, (1.6364, 34.5)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.64988, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, -1.1804103e-03, 2.2329945e-03, -1.9711382e-03, 4.4551577e-04, -1.9615356e-05, 5.5820916e-05, -3.1854677e-05, 4.5271047e-06, 0.0),
    10: (0.0, 8.5939603e-03, -1.5550297e-02, 1.2774164e-02, -4.2858468e-03, -2.7637656e-04, 3.2480745e-04, 1.2564231e-04, -8.8036521e-05, 1.2375992e-05),
    11: (0.0, 4.5990284e-03, -4.1208461e-03, 6.7832681e-04, 1.1147068e-03, -6.6155419e-04, 5.3336356e-05, 5.4826563e-05, -1.7612302e-05, 1.6483969e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-5")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
