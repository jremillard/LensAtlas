"""US9671594B2/example-7: camera lens, 9 elements, 35.566 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 35.566 / 2.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.86396, 2.75, (1.883, 40.76)),  # 1
    (187.87528, 0.1, None),
    (26.59632, 4.14, (1.755, 52.32)),
    (-612.95, 1.05, (1.89286, 20.36)),
    (89.40276, 3.08, None),  # 5
    (-247.49764, 0.81, (1.741, 52.64)),
    (19.65838, 7.39, None),
    (INF, 4.43, None),  # 8: stop
    (70.78115, 3.12, (1.61644, 63.68)),
    (-25.83658, 0.23, None),  # 10
    (-24.13413, 4.39, (1.7725, 49.6)),
    (-10.712, 0.86, (1.60342, 38.03)),
    (22.472, 7.48, (1.7725, 49.6)),
    (-22.472, 5.5, None),
    (-14.20456, 1.26, (1.51565, 63.12)),  # 15
    (-76.47328, 8.654, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.788, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    9: (-1.04748686, -1.2643757e-18, 1.021692e-05, 2.186478e-05, -6.9433166e-05, 4.7723505e-05, -1.4696368e-05, 9.4009715e-07, 7.7870159e-07, -2.3390811e-07, 1.0087428e-08, 6.7459401e-09, -1.218427e-09, -8.2238889e-12, 2.2465541e-11, -1.902732e-12, -7.6964398e-14, 1.848246e-14, -7.4588583e-16),
    10: (-0.54007933, -1.2747005e-17, 1.4016931e-05, 1.5103804e-04, -2.2790821e-04, 1.4011375e-04, -3.8235968e-05, 1.0173002e-06, 1.8791236e-06, -3.176437e-07, -3.0545741e-08, 1.1424148e-08, -5.0369035e-11, -2.0406393e-10, 9.1999895e-12, 1.951188e-12, -1.3393169e-13, -7.9478221e-15, 6.6921794e-16),
    15: (-2.6703883, 5.8480884e-18, 1.0770917e-05, 1.4649414e-04, -8.2786006e-05, 1.2310906e-05, 1.6308258e-06, -6.3890595e-07, 2.5697721e-08, 1.0562097e-08, -1.2976636e-09, -3.1107963e-11, 1.6643896e-11, -1.0362919e-12, -6.4890221e-14, 1.1725064e-14, -2.3337995e-16, -3.7550897e-17, 1.7303248e-18),
    16: (9.635854, 1.7056924e-18, 3.0808419e-04, -2.7002421e-05, -3.4907325e-05, 1.1179913e-05, -5.6151194e-07, -2.5345123e-07, 3.5310434e-08, 2.0771155e-09, -6.8236066e-10, 1.8178443e-11, 5.7618289e-12, -4.7002951e-13, -1.40415e-14, 3.0623247e-15, -6.0945939e-17, -6.5919127e-18, 2.7060223e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671594B2/example-7")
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
