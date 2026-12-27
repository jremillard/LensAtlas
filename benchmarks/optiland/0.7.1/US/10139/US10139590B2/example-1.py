"""US10139590B2/example-1: miniature camera lens, 6 elements, 6.357 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.357 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.96626, 1.041, (1.58913, 61.13)),  # 1
    (6.04412, 1.452, None),
    (39.31445, 2.303, (1.53114, 55.43)),
    (-14.82695, 1.249, None),
    (INF, 0.05, None),  # 5: stop
    (8.12612, 3.986, (1.755, 52.32)),
    (-9.59351, 0.213, None),
    (13.45347, 0.862, (1.6335, 23.62)),
    (4.49407, 0.272, None),
    (6.95694, 3.535, (1.53114, 55.43)),  # 10
    (-6.90337, 0.653, None),
    (-7.61947, 1.0, (1.6335, 23.62)),
    (64.0, 0.5, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 3.018, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-2.3121862, 0.0, -4.4258557e-04, -1.9845611e-03, 2.3590298e-03, -8.4077086e-04, -2.8379594e-04, 2.6375152e-04, -1.7484872e-05, -2.5466482e-05, 4.4810552e-06, 1.0584876e-06, -2.5467682e-07, -1.6115682e-08, 4.7985712e-09),
    4: (-4.4886953, 3.4019471e-18, -2.09341e-03, 1.5756263e-03, -1.398901e-03, 4.5961367e-04, 1.2210694e-04, -1.102672e-04, 1.0181918e-05, 8.3910793e-06, -1.7670355e-06, -2.5951248e-07, 8.1113e-08, 2.7348614e-09, -1.2360429e-09),
    8: (-5.7906717, 7.5148512e-18, -1.2840622e-02, -2.7330482e-03, 1.9061964e-03, 2.3899366e-04, -1.2563519e-04, -1.0156591e-05, 2.736063e-06, 6.3152907e-07, -2.2119539e-08, -2.1257166e-08, 1.3588309e-10, 2.864894e-10, -7.2221727e-12),
    9: (-0.11046299, -1.5361009e-17, -1.4034463e-02, -3.8747158e-03, 1.05811e-03, 1.1441788e-03, -5.0726998e-05, -1.7529566e-04, 1.7461924e-05, 8.8682424e-06, -6.8825784e-07, -2.9054335e-07, 1.3351831e-08, 3.5769552e-09, 3.1245372e-11),
    10: (0.234374, 5.6977853e-18, 4.6667347e-03, -6.3317864e-04, -2.7486415e-03, 1.3925749e-03, 2.9390443e-04, -2.6302044e-04, 5.8761963e-06, 1.795607e-05, -1.5150828e-06, -6.0863415e-07, 7.2012132e-08, 7.5194384e-09, -1.036575e-09),
    11: (-5.9849832, -1.0561143e-17, 1.1764196e-02, 9.4776724e-04, -2.7589356e-03, 7.9001135e-04, 2.5670125e-04, -1.4739602e-04, -1.3817352e-05, 1.0413297e-05, 1.2273567e-06, -3.6660398e-07, -5.8212564e-08, 4.7732006e-09, 9.7897662e-10),
    12: (-4.3793212, -8.0610909e-18, 1.1546156e-02, 7.7476464e-03, -8.8844533e-03, 7.3722187e-04, 1.4796068e-03, -4.1910423e-04, -9.8387083e-05, 4.7164227e-05, 1.445388e-06, -2.1509924e-06, 1.1307183e-07, 3.5562844e-08, -3.6558908e-09),
    13: (2.8790801, 2.0888022e-16, 9.1058223e-03, -2.8814135e-03, 1.5175227e-03, -8.3714749e-04, -3.0163393e-04, 3.2079338e-04, -4.5769308e-05, -1.5926607e-05, 3.4187946e-06, 5.6421745e-07, -1.3667759e-07, -6.5987652e-09, 1.8087969e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-1")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
