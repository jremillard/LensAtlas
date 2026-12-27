"""US10139590B2/example-2: miniature camera lens, 6 elements, 6.582 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.582 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-10.87058, 0.84, (1.58913, 61.13)),  # 1
    (6.06399, 1.55, None),
    (INF, 2.484, (1.53156, 55.12)),
    (-8.1108, 1.111, None),
    (INF, -0.232, None),  # 5: stop
    (10.32025, 3.417, (1.755, 52.32)),
    (-10.32023, 0.28, None),
    (13.3176, 0.753, (1.6336, 23.61)),
    (4.5764, 0.1, None),
    (7.10608, 4.037, (1.53156, 55.12)),  # 10
    (-8.83097, 0.446, None),
    (-15.94691, 2.0, (1.6336, 23.61)),
    (19.05843, 0.3, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 3.019, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 0.0, -8.3520549e-04, -1.5698433e-03, 1.5222118e-03, -4.1651966e-04, -1.6662525e-04, 1.1790947e-04, -4.9112962e-06, -9.5642771e-06, 1.4569379e-06, 3.315215e-07, -7.1942896e-08, -4.2030381e-09, 1.1476037e-09),
    4: (-4.4978006, 1.8645569e-18, -2.7977619e-03, 1.3841842e-03, -9.546863e-04, 3.281795e-04, 6.429152e-05, -7.4566204e-05, 9.335698e-06, 5.235671e-06, -1.2244922e-06, -1.4838599e-07, 4.9539889e-08, 1.425359e-09, -6.8029517e-10),
    8: (-5.7768349, -3.4986119e-18, -1.0322633e-02, -1.5384476e-03, 1.8011334e-03, 8.4955728e-05, -1.4294059e-04, 7.6389451e-07, 5.0762253e-06, 2.1337984e-07, -1.3920351e-07, -1.2959285e-08, 2.8105455e-09, 2.1965619e-10, -3.0529027e-11),
    9: (-0.09019473, 5.2138622e-17, -1.0592209e-02, -2.7026012e-03, 6.9116202e-04, 9.7201545e-04, -5.1488084e-05, -1.5500939e-04, 1.9966755e-05, 7.6889792e-06, -9.1736376e-07, -2.5055445e-07, 2.1354092e-08, 3.0451276e-09, -8.5305488e-11),
    10: (0.3129546, 1.8794657e-17, 3.9946016e-03, -7.2892168e-04, -2.2055431e-03, 1.1419096e-03, 1.99857e-04, -1.9116405e-04, 6.4689744e-06, 1.1909862e-05, -1.0774623e-06, -3.6971697e-07, 4.4410282e-08, 4.1906494e-09, -5.7324597e-10),
    11: (-5.8456078, 2.4643998e-17, 4.1432701e-03, 1.1768742e-03, -2.1924793e-03, 4.6029745e-04, 2.378218e-04, -1.0016543e-04, -1.4446866e-05, 7.181114e-06, 1.1384151e-06, -2.5217558e-07, -4.8213941e-08, 3.2139965e-09, 7.477484e-10),
    12: (-4.4000692, 0.0, -2.0846435e-03, 3.6167462e-03, -3.6003465e-03, 5.0697266e-04, 4.8487858e-04, -2.1341143e-04, -1.3884075e-05, 2.0585538e-05, -1.2628637e-06, -8.093082e-07, 9.4206743e-08, 1.1534656e-08, -1.7511888e-09),
    13: (-1.73051826, 2.6530136e-16, 2.7409824e-04, -2.8428064e-03, 2.4218724e-03, -7.1922721e-04, -3.3064899e-04, 2.6229797e-04, -3.2861378e-05, -1.2381815e-05, 2.4713816e-06, 4.1472167e-07, -9.5292465e-08, -4.5905135e-09, 1.1984126e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-2")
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
