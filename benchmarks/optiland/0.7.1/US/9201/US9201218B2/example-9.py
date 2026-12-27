"""US9201218B2/example-9: miniature camera lens, 5 elements, 4.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.469, 0.39, (1.53391, 55.89)),
    (10.465, 0.3, None),
    (-6.0035, 0.35, (1.6352, 21.95)),
    (-104.783, 0.27, None),  # 5
    (-9.8975, 0.57, (1.53391, 55.89)),
    (-12.5354, 0.46, None),
    (-3.6728, 0.38, (1.6352, 21.95)),
    (-6.1174, 0.1, None),
    (1.9437, 1.04, (1.53391, 55.89)),  # 10
    (1.5725, 0.49, None),
    (INF, 0.14, (1.51633, 64.14)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A14
    2: (-24.074051, -1.7267984e-02, 1.3554484e+00, -4.0743393e+00, 1.7418071e+01, -7.6588985e+01, 2.1700923e+02, -3.5258181e+02, 2.4347932e+02, 1.6593195e+02, -4.8069931e+02, 3.7562728e+02, -1.0704515e+02),
    3: (-44.361386, -5.5049453e-02, 1.2350644e+00, -1.2362109e+01, 6.4029638e+01, -1.7562854e+02, 1.6272177e+02, 4.9668781e+02, -2.0413014e+03, 3.4495077e+03, -3.2397971e+03, 1.6555658e+03, -3.6104608e+02),
    4: (-42.095297, 5.0129463e-03, -3.4609187e-02, 5.5041263e-02, -2.539108e-01, 5.1398004e-01, 2.7066578e+00, -1.0694091e+01, 6.0999475e+00, 2.8768544e+01, -6.2705167e+01, 5.1014342e+01, -1.5470461e+01),
    5: (-75.422301, 4.99516e-02, -6.6836562e-01, 4.9357265e+00, -1.7674046e+01, 2.4012423e+01, 4.0602672e+01, -2.1213126e+02, 3.3838443e+02, -2.1431275e+02, -3.7878214e+01, 1.1937192e+02, -4.4560784e+01),
    6: (-2.7055356, -6.1046197e-02, 1.9044223e-01, -4.434982e-01, -3.9086412e+00, 1.9449963e+01, -3.4578328e+01, 9.7958592e+00, 5.8822528e+01, -9.639452e+01, 6.0384495e+01, -1.2189966e+01, -1.1627571e+00),
    7: (-13.275507, 2.3330056e-02, -5.0662386e-01, 2.7453463e+00, -9.2365474e+00, 1.804875e+01, -2.1650148e+01, 1.3764769e+01, 9.9270297e-01, -1.0050417e+01, 8.4555548e+00, -3.1457528e+00, 4.488239e-01),
    8: (-0.28575378, 1.5579094e-01, -1.5684699e-01, 6.3718496e-01, -5.6800513e-01, -1.024757e+00, 1.1650653e+00, 1.147659e+00, -2.1244802e+00, 4.5736917e-01, 8.4698323e-01, -6.0463749e-01, 1.2289106e-01),
    9: (-3.8179769, 1.2128847e-01, 4.8219675e-02, -5.2034869e-01, 1.2671344e+00, -1.871792e+00, 1.4283804e+00, -3.9135851e-01, -1.4142568e-01, 9.8200254e-02, 8.2309365e-03, -1.5553344e-02, 2.7551817e-03),
    10: (-9.5071436, 1.7460956e-01, -9.2584787e-01, 2.1822043e+00, -4.0034188e+00, 4.6904458e+00, -3.0882565e+00, 7.2680923e-01, 4.5719118e-01, -4.4601697e-01, 1.6252842e-01, -2.899498e-02, 2.0957035e-03),
    11: (-5.2278163, 1.2623616e-01, -6.033465e-01, 1.076789e+00, -1.2545715e+00, 8.2996362e-01, -8.529845e-02, -3.5837216e-01, 3.3988486e-01, -1.5724847e-01, 4.154297e-02, -5.9900538e-03, 3.6668454e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201218B2/example-9")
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
