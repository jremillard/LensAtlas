"""US9599791B2/example-5: miniature camera lens, 5 elements, 3.865 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.865 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.37486, 0.618, (1.54488, 54.87)),  # 1
    (10.04697, 0.216, None),
    (INF, 0.042, None),  # 3: stop
    (-4.33499, 0.265, (1.63351, 23.63)),
    (-23.99267, 0.457, None),  # 5
    (-11.39922, 0.326, (1.54488, 54.87)),
    (-9.87457, 0.326, None),
    (-2.0045, 0.459, (1.54488, 54.87)),
    (-1.09745, 0.23, None),
    (240.483, 0.458, (1.535, 56.3)),  # 10
    (1.46297, 0.516, None),
    (INF, 0.221, (1.51633, 64.14)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    1: (-4.75808, 2.4676693e-01, -5.7779345e-01, 2.3965663e+00, -4.8746537e+00, 4.556933e+00, -1.6294026e+00),
    2: (-1.00000289051, 3.352243e-03, 2.1492051e-01, -1.3842029e+00, 2.8328474e+00, -2.5112471e+00, 7.7661571e-01),
    4: (-20.105551, 8.8609243e-02, -3.6976981e-01, 1.9053994e+00, -4.578809e+00, 5.17806e+00, -2.2072044e+00),
    5: (-51.693599, 8.5405587e-02, 3.0184724e-02, 9.5271678e-01, -3.1317261e+00, 4.0336277e+00, -1.8671613e+00),
    6: (-5.0978009, 9.4562452e-02, -1.1544343e+00, 1.8970906e+00, -1.0402069e+00, -3.7947331e-01, 3.6044139e-01),
    7: (27.218927, -9.5476845e-02, -6.2743253e-01, 1.0615214e+00, -7.7911072e-01, 2.1386936e-01, -3.8267252e-03),
    8: (2.3499984, -5.2584168e-02, -8.6231398e-01, 2.0382911e+00, -2.3519525e+00, 1.6316045e+00, -5.0060551e-01),
    9: (-2.5458004, -6.3239908e-02, -9.4335096e-02, 2.9653984e-01, -3.5923521e-01, 2.779196e-01, -9.9183052e-02),
    10: (-9.2000184, -2.662344e-02, 1.072061e-01, -2.331055e-01, 1.6845862e-01, -4.8786357e-02, 4.9299152e-03),
    11: (-6.1344724, -1.2758255e-01, 2.1718113e-01, -2.4903715e-01, 1.535512e-01, -4.8309632e-02, 6.1315027e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9599791B2/example-5")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
