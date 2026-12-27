"""US12411313B2/example-6: wide-angle lens, 17 elements, 14.43 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.43 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1791.9688, 2.3, (1.51633, 64.06)),  # 1
    (27.6931, 7.1321, None),
    (46.1782, 0.87, (1.437, 95.1)),
    (18.7642, 7.3552, None),
    (-24.234, 0.97, (1.437, 95.1)),  # 5
    (723.5215, 5.0563, (1.95375, 32.32)),
    (-34.4925, 1.1595, None),
    (-21.481, 0.89, (1.7552, 27.51)),
    (112.6781, 2.4253, (1.8707, 40.73)),
    (-64.9397, 0.1002, None),  # 10
    (96.6071, 2.8659, (1.80139, 45.45)),
    (-85.8422, 3.4454, None),
    (INF, 8.2421, None),  # 13: stop
    (-56.2722, 0.97, (1.51742, 52.43)),
    (22.7859, 5.2872, (1.65161, 58.42)),  # 15
    (-91.441, 3.3234, None),
    (21.7807, 8.5621, (1.55032, 75.5)),
    (-22.3663, 1.0, (2.0509, 26.94)),
    (-46.8392, 0.1002, None),
    (57.7442, 3.6097, (1.95906, 17.47)),  # 20
    (-70.894, 0.1907, None),
    (53.1373, 4.0007, (1.437, 95.1)),
    (-40.0092, 0.9, (1.95906, 17.47)),
    (65.6417, 1.8731, None),
    (-447.7352, 1.32, (1.68948, 31.02)),  # 25
    (555.6263, 3.081, None),
    (-231.9241, 1.0, (1.85896, 22.73)),
    (146.3368, 2.0098, (1.497, 81.54)),
    (-165.7402, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0931, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, -1.8076158e-05, 4.6829573e-04, -8.8413242e-05, 5.681732e-06, 7.0823083e-07, -1.22515e-07, -3.0045614e-10, 9.6596422e-10, -3.0060172e-11, -3.94843e-12, 2.0947706e-13, 8.1229756e-15, -6.5811903e-16, -4.9821175e-18, 1.0208666e-18, -8.4292551e-21, -6.3243112e-22, 1.1242649e-23),
    2: (0.0, 0.0, 3.593207e-04, -1.6854851e-05, -1.0413773e-05, 1.6125482e-06, 1.353887e-07, -3.8266175e-08, -4.5526325e-10, 4.6164999e-10, -7.6715746e-12, -3.1911224e-12, 1.0053514e-13, 1.2783063e-14, -5.1600895e-16, -2.763158e-17, 1.2727858e-18, 2.4950492e-20, -1.2459275e-21),
    11: (0.0, 4.027158e-20, 1.4964289e-05, 1.3049468e-06, -2.0807364e-06, 7.7509858e-07, -9.0708622e-08, -2.0323237e-08, 6.6665254e-09, -1.7230209e-10, -1.4262246e-10, 1.3695463e-11, 1.2536775e-12, -2.1642783e-13, -1.8363531e-15, 1.4715734e-15, -3.6516904e-17, -3.7844211e-18, 1.6268771e-19),
    12: (0.0, 4.027158e-20, 3.3048835e-05, -1.3029358e-05, 3.5107439e-06, 7.6974311e-09, -1.8739319e-07, 2.2057514e-08, 4.1438664e-09, -8.6419414e-10, -3.9962447e-11, 1.6393575e-11, -7.0879784e-14, -1.7325455e-13, 5.3558021e-15, 9.7513748e-16, -4.6117714e-17, -2.2765232e-18, 1.3263875e-19),
    25: (0.0, -3.0902746e-05, 3.4468533e-05, -6.4538474e-05, 3.1813845e-05, -9.4088307e-06, 1.8456129e-06, -2.3883282e-07, 1.4626522e-08, 6.6517838e-10, -1.6066051e-10, 9.9262759e-12, -7.3916213e-13, 3.2412021e-15, 1.3144831e-14, -4.5509887e-16, -1.5298726e-16, 1.4794423e-17, -3.9362049e-19),
    26: (0.0, -4.0650915e-05, 1.9022739e-04, -9.4016564e-05, 2.5124825e-05, -1.4629341e-06, -4.935573e-07, 6.2587362e-08, 5.0850875e-09, -9.4930234e-10, 1.2850444e-11, -9.1423949e-12, 2.5627003e-12, -1.3352299e-13, -1.3227263e-14, 1.7803284e-15, -6.4227014e-17, -1.4304041e-19, 4.1977071e-20),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-6")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
