"""US9568711B2/example-3: miniature camera lens, 5 elements, 3.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.53, 0.68, (1.54488, 54.87)),
    (-9.6251, 0.04, None),
    (63.8202, 0.29, (1.63351, 23.63)),
    (2.8161, 0.46, None),  # 5
    (-27.8346, 0.28, (1.61399, 25.48)),
    (16.2178, 0.26, None),
    (-2.6841, 0.75, (1.54488, 54.87)),
    (-0.858, 0.28, None),
    (-5.8276, 0.32, (1.54488, 54.87)),  # 10
    (1.3572, 0.55, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.48, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.16624656, -7.1315057e-02, 7.2180653e-01, -5.1689612e+00, 3.5999388e+01, -2.0909649e+02, 8.9907373e+02, -2.7872872e+03, 6.2918264e+03, -1.0438292e+04, 1.2664581e+04, -1.0950312e+04, 6.3801242e+03, -2.2376366e+03, 3.555252e+02),
    3: (-29.327038, -1.2616191e-01, 6.6073379e-01, -1.1882773e+00, -1.259569e+00, 8.5588182e+00, -9.9340548e+00, -4.5906707e+00, 1.2505828e+01, -1.8307921e+00, 1.2014556e+01, -4.7120443e+01, 5.2026106e+01, -2.3107503e+01, 3.3180389e+00),
    4: (-748726.74, -4.7548465e-02, 9.0108561e-02, -2.2701518e-01, 9.2341977e+00, -8.3479651e+01, 4.0360225e+02, -1.2737282e+03, 2.8491233e+03, -4.6716518e+03, 5.6165801e+03, -4.8168075e+03, 2.7792125e+03, -9.621027e+02, 1.5022598e+02),
    5: (-0.910696747, 3.1636657e-02, -4.8171518e-01, 2.1530659e+00, -4.4431058e+00, 1.9372773e+00, 9.0774649e+00, -1.5171445e+01, 4.9520569e+00, 7.3422486e-03, 1.3099443e+01, -1.4351927e+01, -4.3981805e+00, 1.2300208e+01, -4.6803596e+00),
    6: (-3675281.1, -7.566506e-02, 6.3115682e-01, -3.7313615e+00, 7.1250252e+00, -2.8889621e+00, -1.2922572e+01, 2.1356885e+01, -5.1826223e+00, -8.5798083e+00, -8.0545716e+00, 2.6213435e+01, -1.8468827e+01, 4.2806974e+00, 4.1327603e-02),
    7: (24.693674, 1.7749622e-02, -5.3940038e-01, 3.7528508e+00, -2.4624976e+01, 1.1074925e+02, -3.5932561e+02, 8.5583687e+02, -1.5031471e+03, 1.9394055e+03, -1.8119018e+03, 1.1900936e+03, -5.200828e+02, 1.3554746e+02, -1.5921139e+01),
    8: (-0.46514322, -7.2996098e-02, 1.3129874e-01, 5.8443983e-01, -6.6583497e+00, 2.9526958e+01, -8.5052759e+01, 1.7657881e+02, -2.7055081e+02, 3.0574437e+02, -2.5201468e+02, 1.480527e+02, -5.9085565e+01, 1.4410998e+01, -1.6197166e+00),
    9: (-1.20266329, 1.6519487e-02, 2.9989219e-01, -7.4841523e-01, 4.1981097e+00, -1.7080227e+01, 4.4001795e+01, -7.8899504e+01, 1.0357519e+02, -1.0055225e+02, 7.1163418e+01, -3.5515189e+01, 1.178766e+01, -2.3272228e+00, 2.0638187e-01),
    10: (-3.1250433, -1.011325e-01, 4.211581e-01, -1.1994295e+00, 3.1803789e+00, -7.3316717e+00, 1.3109818e+01, -1.7401078e+01, 1.6838281e+01, -1.1741602e+01, 5.8126369e+00, -1.9877495e+00, 4.4566491e-01, -5.8878733e-02, 3.4729033e-03),
    11: (-1.0017713791, 1.1408982e-02, -9.0007559e-01, 1.5861335e+00, -2.0811826e+00, 3.0348268e+00, -4.5479411e+00, 5.4653183e+00, -4.7977526e+00, 3.0217649e+00, -1.3530272e+00, 4.2135372e-01, -8.6912679e-02, 1.0682775e-02, -5.9134165e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9568711B2/example-3")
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
