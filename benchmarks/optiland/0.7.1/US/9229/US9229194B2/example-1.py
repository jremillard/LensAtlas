"""US9229194B2/example-1: miniature camera lens, 5 elements, 4.138 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.138 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.51718, 0.729, (1.54488, 54.87)),
    (-11.7165, 0.047, None),
    (-56.72061, 0.274, (1.63351, 23.63)),
    (2.70999, 0.471, None),  # 5
    (-170.56362, 0.276, (1.63351, 23.63)),
    (47.94746, 0.299, None),
    (-2.4955, 0.684, (1.54488, 54.87)),
    (-1.02752, 0.29, None),
    (3.24524, 0.304, (1.54488, 54.87)),  # 10
    (0.97297, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.604, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-0.01624812, 0.0, 1.5338434e-01, -3.4310176e+00, 3.4973141e+01, -2.2421799e+02, 9.8681803e+02, -3.0961377e+03, 7.0764762e+03, -1.1895672e+04, 1.4624005e+04, -1.2810114e+04, 7.5615583e+03, -2.6870607e+03, 4.326186e+02),
    3: (0.1884153, 0.0, -1.1794197e-01, 6.9042044e-01, -3.4105661e+00, 9.2889728e+00, -9.5766717e+00, -4.317128e+00, 1.2893534e+01, -3.2371282e+00, 1.4237284e+01, -5.4344747e+01, 6.1963969e+01, -2.8175158e+01, 4.0633772e+00),
    4: (-121422.66, 0.0, -2.5937414e-01, 2.7149611e-01, 9.7123288e+00, -9.0103238e+01, 4.4141755e+02, -1.4138845e+03, 3.2059093e+03, -5.3235135e+03, 6.4837197e+03, -5.6368108e+03, 3.2959344e+03, -1.1542995e+03, 1.8194489e+02),
    5: (1.5465615, 0.0, -1.1687639e-01, 5.9663902e-01, -1.6047754e+00, 6.5192549e-01, 7.6784137e+00, -1.5598916e+01, 7.319532e+00, 8.1129711e-01, 1.168811e+01, -1.5172207e+01, -3.01849e+00, 9.7090928e+00, -2.8022385e+00),
    6: (-345781.05, 0.0, -8.946496e-02, -1.8875688e+00, 6.3826902e+00, -6.4304528e+00, -9.1782744e+00, 2.322635e+01, -7.2661943e+00, -9.4905591e+00, -1.2166042e+01, 3.3680261e+01, -2.0644327e+01, 3.740314e+00, -1.3829754e-01),
    7: (1886.3848, 0.0, -5.7056556e-01, 3.8581455e+00, -2.5847858e+01, 1.1915696e+02, -3.9342316e+02, 9.4994492e+02, -1.6905318e+03, 2.2102076e+03, -2.092292e+03, 1.3922566e+03, -6.1626959e+02, 1.628134e+02, -1.9483142e+01),
    8: (-8.7308213, 0.0, -2.2440093e-01, 1.2253766e+00, -7.6045064e+00, 3.1969539e+01, -9.3142243e+01, 1.9618715e+02, -3.0446338e+02, 3.4847199e+02, -2.9104044e+02, 1.7326268e+02, -7.0009019e+01, 1.7263804e+01, -1.9630206e+00),
    9: (-3.1254239, 0.0, -1.6888011e-01, -3.1033447e-01, 4.3654133e+00, -1.8533827e+01, 4.8226929e+01, -8.7567639e+01, 1.165153e+02, -1.1462282e+02, 8.2166041e+01, -4.1539928e+01, 1.3970608e+01, -2.7892809e+00, 2.4806012e-01),
    10: (-159.79324, 0.0, -2.586037e-02, -9.6795987e-01, 3.437153e+00, -7.9818039e+00, 1.435711e+01, -1.9322423e+01, 1.894299e+01, -1.3378661e+01, 6.7106403e+00, -2.3250435e+00, 5.2826763e-01, -7.0917138e-02, 4.2839227e-03),
    11: (-4.0279787, 9e-05, -7.6289873e-01, 1.5378897e+00, -2.1649878e+00, 3.2740606e+00, -4.9850185e+00, 6.067429e+00, -5.3967319e+00, 3.4438417e+00, -1.5622355e+00, 4.9290146e-01, -1.0300552e-01, 1.2828582e-02, -7.2042136e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9229194B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
