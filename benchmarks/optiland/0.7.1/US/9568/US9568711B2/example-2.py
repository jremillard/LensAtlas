"""US9568711B2/example-2: miniature camera lens, 5 elements, 3.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.79 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.7111, 0.65, (1.54488, 54.87)),
    (-38.4983, 0.04, None),
    (27.8449, 0.28, (1.63351, 23.63)),
    (3.2507, 0.46, None),  # 5
    (-50.5759, 0.28, (1.63351, 23.63)),
    (17.318, 0.25, None),
    (-3.5641, 0.69, (1.54488, 54.87)),
    (-0.8444, 0.3, None),
    (-8.2232, 0.32, (1.54488, 54.87)),  # 10
    (1.2919, 0.55, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.69, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.188068, -7.3103389e-02, 7.1669191e-01, -5.1734138e+00, 3.5997253e+01, -2.0909788e+02, 8.9907338e+02, -2.7872866e+03, 6.2918274e+03, -1.0438286e+04, 1.2664584e+04, -1.0950308e+04, 6.3801222e+03, -2.2376351e+03, 3.5552547e+02),
    3: (17.839814, -1.357504e-01, 6.5876206e-01, -1.1884781e+00, -1.2584647e+00, 8.5607784e+00, -9.9315492e+00, -4.5879059e+00, 1.250958e+01, -1.8252878e+00, 1.2018879e+01, -4.7117866e+01, 5.2029299e+01, -2.3106772e+01, 3.3107258e+00),
    4: (-2940.1229, -4.4885957e-02, 8.9944179e-02, -2.2780119e-01, 9.2348637e+00, -8.3478667e+01, 4.0360259e+02, -1.2737372e+03, 2.8491238e+03, -4.6716505e+03, 5.6165812e+03, -4.8167927e+03, 2.7792166e+03, -9.6211312e+02, 1.5022597e+02),
    5: (-0.78541312, 3.6296691e-02, -4.7865886e-01, 2.1508705e+00, -4.4493128e+00, 1.9301237e+00, 9.0706403e+00, -1.5177952e+01, 4.9488901e+00, 7.2660749e-03, 1.3114645e+01, -1.4342419e+01, -4.3907441e+00, 1.2295988e+01, -4.6749594e+00),
    6: (-36905980.0, -8.8881418e-02, 6.3214308e-01, -3.7300664e+00, 7.1255506e+00, -2.8884324e+00, -1.2921242e+01, 2.1360755e+01, -5.1770436e+00, -8.5745828e+00, -8.0452423e+00, 2.6218286e+01, -1.8463386e+01, 4.2902841e+00, 5.1834895e-02),
    7: (23.039523, 1.0527561e-02, -5.4485188e-01, 3.7506998e+00, -2.4625106e+01, 1.1074963e+02, -3.5932525e+02, 8.5583778e+02, -1.5031472e+03, 1.9394051e+03, -1.8119023e+03, 1.1900926e+03, -5.2008418e+02, 1.3554577e+02, -1.5923693e+01),
    8: (-0.50467546, -5.9454329e-02, 1.3950824e-01, 5.8633134e-01, -6.6580655e+00, 2.9526491e+01, -8.5052585e+01, 1.7657874e+02, -2.7055068e+02, 3.057446e+02, -2.5201463e+02, 1.4805268e+02, -5.9085549e+01, 1.4410739e+01, -1.6200996e+00),
    9: (-1.20111296, 2.4617519e-02, 2.96386e-01, -7.507735e-01, 4.1973058e+00, -1.7080488e+01, 4.4001783e+01, -7.8899424e+01, 1.0357528e+02, -1.0055218e+02, 7.1163493e+01, -3.5515133e+01, 1.1787702e+01, -2.3271747e+00, 2.0643507e-01),
    10: (-2.9934024, -1.0081532e-01, 4.2197981e-01, -1.1992691e+00, 3.1803852e+00, -7.3316999e+00, 1.310981e+01, -1.7401077e+01, 1.6838279e+01, -1.1741603e+01, 5.8126363e+00, -1.9877485e+00, 4.4566439e-01, -5.8878456e-02, 3.4731448e-03),
    11: (-0.9938096329, 1.6913983e-02, -8.9804171e-01, 1.5872196e+00, -2.0805948e+00, 3.0350106e+00, -4.5478982e+00, 5.4653253e+00, -4.7977551e+00, 3.0217632e+00, -1.3530285e+00, 4.2135351e-01, -8.691277e-02, 1.0682752e-02, -5.9133165e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9568711B2/example-2")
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
