"""US9285565B2/example-9: miniature camera lens, 5 elements, 3.653 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.653 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.44, 0.591, (1.54488, 54.87)),
    (45.47208, 0.112, None),
    (-3.45885, 0.253, (1.6335, 23.62)),
    (45.44091, 0.172, None),  # 5
    (2.77771, 0.261, (1.6335, 23.62)),
    (2.5641, 0.475, None),
    (-3.98582, 0.664, (1.54488, 54.87)),
    (-1.10372, 0.431, None),
    (45.31286, 0.291, (1.54488, 54.87)),  # 10
    (1.29221, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-2.4251521, -3.7353942e-01, 3.6916963e+00, -1.9815076e+01, 8.4823768e+01, -2.4730758e+02, 4.1792656e+02, -3.0049459e+02, -1.2305813e+02, 2.5747772e+02, 1.7785995e+02, -5.2862191e+02, 3.6420956e+02, -8.6305893e+01),
    3: (8.9447036, -2.3829652e-01, 2.0975551e+00, -1.0296516e+01, 3.6560021e+01, -9.0833148e+01, 1.381119e+02, -9.5905589e+01, -2.8921798e+01, 9.0296829e+01, -3.3871202e+01, -2.5458278e+01, 2.4332656e+01, -5.9592346e+00),
    4: (-28.472798, 2.4736423e-01, -1.4160125e-01, -2.2396498e+00, 9.8264275e+00, -1.1166603e+01, -1.6998121e+01, 5.4818445e+01, -4.668482e+01, 2.6356956e+01, -7.2080768e+01, 1.1618748e+02, -7.4628524e+01, 1.6629462e+01),
    5: (3.6406486, -1.1559494e-01, 1.250456e+00, 1.4462824e+00, -3.364606e+01, 1.351619e+02, -2.7774098e+02, 3.6356941e+02, -3.7359485e+02, 2.4252694e+02, 2.1321107e+02, -6.8819491e+02, 5.9655751e+02, -1.803887e+02),
    6: (-10.1517383, -7.5027903e-02, -1.1706467e-02, -5.2883836e+00, 1.8264647e+01, -9.5942084e+00, -6.593299e+01, 1.9518311e+02, -3.1311553e+02, 3.2553973e+02, -1.3583746e+02, -1.2143492e+02, 1.6836726e+02, -5.6342097e+01),
    7: (1.5839657, -1.690373e-01, -6.8452717e-01, 5.1505326e+00, -2.1044345e+01, 4.9141843e+01, -6.031869e+01, 2.2540741e+01, 2.6010141e+01, -8.0331498e+00, -6.1597026e+01, 8.8869138e+01, -5.1653408e+01, 1.1633631e+01),
    8: (-3.5911994, -4.2489553e-01, 5.2245281e+00, -2.6929871e+01, 6.71171e+01, -7.2064353e+01, -1.8315527e+01, 1.2405992e+02, -1.0065325e+02, -1.8760885e+00, 2.772627e+01, 1.0229777e+01, -2.0064075e+01, 5.930206e+00),
    9: (-0.67903156, 2.3153602e-01, 1.0233543e+00, -9.3728056e+00, 3.0619036e+01, -5.6637712e+01, 6.5450084e+01, -4.789382e+01, 2.219931e+01, -8.5696914e+00, 5.7312201e+00, -3.9474929e+00, 1.4625586e+00, -2.1235946e-01),
    10: (8.8809135, -4.4904756e-01, 2.782354e-01, -6.5885413e-02, 7.5782446e-01, -1.3996353e+00, 9.2701512e-01, -1.4265622e-01, -1.0351622e-01, 4.4189176e-02, -5.5593721e-03, 2.5357339e-03, -1.2858828e-03, 1.7921148e-04),
    11: (-1.21839738, -7.8898392e-01, 9.3234503e-01, -7.2118333e-01, 8.8235457e-01, -1.0097126e+00, 6.1146493e-01, -1.0685921e-01, -9.7154273e-02, 9.0375649e-02, -4.4808449e-02, 1.5182084e-02, -3.1019681e-03, 2.7546445e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-9")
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
