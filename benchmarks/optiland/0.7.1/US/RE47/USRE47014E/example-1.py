"""USRE47014E/example-1: miniature camera lens, 5 elements, 5.69 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.69 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.7839, 0.53697, (1.5346, 56.3)),
    (-36.8497, 0.08287, None),
    (8.1562, 0.3, (1.6142, 26)),
    (2.024, 0.49004, None),  # 5
    (4.7722, 0.5446, (1.5346, 56.3)),
    (6.5369, 0.48711, None),
    (-1.6692, 0.44978, (1.5346, 56.3)),
    (-1.7486, 0.2743, None),
    (3.1053, 0.99632, (1.5346, 56.3)),  # 10
    (2.6949, 0.9, None),
    (INF, 0.21, (1.51633, 64.12)),
    (INF, 1.09751, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.6414807e-03, 3.4244562e-02, -3.5162391e-02, 7.2884223e-03, 1.6282392e-02, -1.328657e-02, 0.0),
    3: (0.0, 7.921178e-02, -4.3839669e-02, -7.6746172e-03, -1.1892911e-02, -1.0264347e-02, 1.3571981e-02, 0.0),
    4: (0.0, 6.8255774e-02, -5.5078565e-02, -8.4020557e-03, -1.3405905e-02, -3.3193102e-03, 1.402615e-02, 0.0),
    6: (0.0, -6.8806298e-02, 5.5162308e-03, 9.5610071e-03, -7.702623e-03, -1.1260551e-02, 5.1394464e-03, 0.0),
    7: (0.0, -8.3816907e-02, 6.4066471e-03, -7.849937e-03, -1.9790795e-02, 4.0753526e-03, 1.8631791e-04, 0.0),
    8: (0.0, 1.1254679e-01, -1.3203205e-01, 1.4635128e-01, -9.0218095e-02, 2.7510752e-03, 6.2647402e-03, 0.0),
    9: (-0.9158986, 3.5033555e-02, 4.7692822e-03, 1.0837748e-02, -5.3011858e-03, 3.5563263e-04, 7.083729e-05, 0.0),
    10: (0.0, -9.1591404e-02, 3.1997817e-02, -8.0405225e-03, 8.1598968e-04, 1.291347e-04, -4.2574901e-05, 3.0352929e-06),
    11: (-7.263842, -4.6752322e-02, 1.3616036e-02, -3.4575303e-03, 5.7070286e-04, -6.0882678e-05, 4.2759142e-06, -1.7802666e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE47014E/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
