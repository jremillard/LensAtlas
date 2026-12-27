"""US9170403B2/example-3: miniature camera lens, 5 elements, 3.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.099, None),  # 1: stop
    (1.60469, 0.323, (1.54488, 54.87)),
    (4.86848, 0.288, None),
    (19.00971, 0.3, (1.63351, 23.63)),
    (3.43603, 0.15, None),  # 5
    (2.22708, 0.341, (1.53391, 55.89)),
    (2.12722, 0.196, None),
    (4.56927, 0.442, (1.54488, 54.87)),
    (-2.32833, 0.709, None),
    (1.98684, 0.457, (1.53391, 55.89)),  # 10
    (0.88863, 0.6, None),
    (INF, 0.11, (1.51633, 64.14)),
    (INF, 0.145, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-0.194794, -2.3294e-02, 1.99905e-01, -1.02452e+00, 2.91865e+00, -4.91667e+00, 4.32149e+00, -1.39594e+00, -3.22121e-01),
    3: (20.3278, -2.52638e-03, -7.38517e-02, -5.90168e-02, -1.922e-01, 7.31501e-01, -1.12933e+00, 5.08727e-01, -9.54592e-02),
    4: (0.0, 5.76429e-02, -9.9784e-01, 4.42409e+00, -1.33623e+01, 2.31639e+01, -2.23552e+01, 1.03554e+01, -1.3502e+00),
    5: (-24.6126, 8.76741e-02, -1.08614e+00, 3.4579e+00, -7.0143e+00, 9.04765e+00, -7.39621e+00, 3.71026e+00, -8.61797e-01),
    6: (-16.0455, -1.8312e-02, -2.99068e-01, -1.87789e-01, 2.60819e+00, -5.46112e+00, 5.01006e+00, -1.9164e+00, 1.7142e-01),
    7: (0.0, -1.76029e-01, 4.36336e-01, -2.99782e+00, 7.53748e+00, -1.02299e+01, 7.91017e+00, -3.4643e+00, 7.05603e-01),
    8: (7.04382, -1.35165e-02, -3.93822e-01, 9.1379e-01, -1.76002e+00, 2.32915e+00, -1.71437e+00, 4.97132e-01, -7.93176e-03),
    9: (-6.25878, -2.67665e-02, -8.47478e-02, -2.85731e-01, 1.14541e+00, -1.79052e+00, 1.59889e+00, -7.24908e-01, 1.2547e-01),
    10: (-3.08434, 5.01469e-02, -8.96038e-01, 6.53182e-01, -4.65284e-02, -1.47829e-01, 1.03363e-01, -3.36665e-02, 4.29159e-03),
    11: (-4.47845, 7.56272e-02, -5.06691e-01, 5.00121e-01, -1.96608e-01, -4.21154e-03, 3.12887e-02, -1.04128e-02, 1.12898e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170403B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
