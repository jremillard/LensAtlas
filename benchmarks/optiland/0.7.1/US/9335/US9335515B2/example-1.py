"""US9335515B2/example-1: miniature camera lens, 5 elements, 3.636 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.636 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.636, None),  # 1: stop
    (1.19954, 0.522, (1.544, 55.9)),
    (7.82207, 0.186, None),
    (-6.43856, 0.271, (1.634, 23.8)),
    (34.78545, 0.262, None),  # 5
    (-4.24759, 0.386, (1.634, 23.8)),
    (-57.28966, 0.246, None),
    (-2.77406, 0.273, (1.544, 55.9)),
    (-1.02032, 0.433, None),
    (-2.1587, 0.861, (1.535, 56.3)),  # 10
    (3.86799, 0.372, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.162767, 3.8480159e-01, -3.46355e-01, 5.8789101e-01, -5.6198333e-01, 3.2480639e-01, 4.4469498e-02),
    3: (-5.997686, 5.9761315e-02, 6.9662691e-02, -3.6112588e-01, 8.9186179e-01, -4.3781974e-01, -4.4961287e-01),
    4: (-39.50324, 1.418516e-01, -4.8341558e-02, 1.8110337e-01, -1.4283424e+00, 3.8591873e+00, -3.9194706e+00),
    5: (-105.1684, 1.8667984e-01, -5.824227e-02, 3.2252165e-01, -5.8586671e-01, 1.3841629e+00, -7.4961301e-01),
    6: (0.0, -2.0634227e-01, -3.24811e-01, 8.2687807e-01, -9.599258e-01, 9.5829837e-01, 0.0),
    7: (0.0, -1.3482881e-01, -1.9433433e-01, 2.5628969e-01, -1.3162879e-01, 9.0937251e-02, 0.0),
    8: (5.297666, 4.7350411e-02, 4.8237336e-02, -5.8124887e-01, 9.1052483e-01, -6.7582867e-01, 2.4979811e-01),
    9: (-3.83918, -2.2704741e-01, 3.3211975e-01, -3.9901521e-01, 2.4826257e-01, -5.8069922e-02, 1.2148345e-02),
    10: (-4.653181, -2.5967139e-02, -3.1598873e-02, 2.2743897e-02, -2.6740347e-03, -3.9931337e-04, 6.8218135e-05),
    11: (-0.4405422, -9.6467957e-02, 3.2494777e-02, -1.487866e-02, 4.6947964e-03, -8.1533907e-04, 5.6526181e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9335515B2/example-1")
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
