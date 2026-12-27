"""US9513467B2/example-1: miniature camera lens, 5 elements, 4.048 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.048 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 4.048, None),  # 1: stop
    (1.68882, 0.753, (1.54488, 54.87)),
    (-469.14531, 0.075, None),
    (-68.53889, 0.36, (1.63351, 23.63)),
    (3.91876, 0.385, None),  # 5
    (4.66774, 0.48, (1.54488, 54.87)),
    (9.50695, 0.425, None),
    (-4.3871, 0.421, (1.63351, 23.63)),
    (-4.69773, 0.112, None),
    (1.34963, 0.554, (1.54488, 54.87)),  # 10
    (0.99224, 0.583, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.364, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-17.617652, 5.47447e-02, -5.9377163e-01, 1.0041325e+01, -5.6165001e+01, 1.7912177e+02, -3.4276737e+02, 3.5663726e+02, -1.1521896e+02, -4.842772e+01, -2.5384589e+02, 7.1111339e+02, -7.1706233e+02, 3.4253913e+02, -6.5312938e+01),
    3: (96.516247, 2.4925745e-02, -2.6523618e-01, 5.7875259e-01, -8.6923694e-01, 1.0385757e+00, -2.3546619e+00, 3.7768431e+00, -1.2705325e+00, -2.454812e+00, -5.8269429e-01, 5.7043894e+00, -3.8161961e+00, -1.5828632e-01, 5.4705875e-01),
    4: (-2.000009, 4.2732603e-03, -1.3754838e-01, 3.5304565e-01, -4.5775303e-01, 1.5726993e-01, 6.4559779e-02, 1.561224e+00, -4.5074759e+00, 4.1967649e+00, -6.3034744e-01, -5.2674947e-01, -8.3477407e-01, 1.0669357e+00, -3.1516693e-01),
    5: (-1.048686132, 3.4198334e-02, -2.0939388e-01, 8.3542775e-01, -1.7507871e+00, 1.5136763e+00, 2.2643547e+00, -4.0144184e+00, -6.5299707e+00, 2.0094792e+01, -1.5519743e+01, -2.2809819e-01, 5.4425263e+00, -1.8060899e+00, -3.8050295e-02),
    6: (-151.62912, -7.3351663e-02, 7.2570993e-01, -2.0211678e+00, 2.6113106e+00, -1.9572097e+00, 1.3883165e+00, -1.1573284e+00, -3.8325696e-01, 2.5399998e+00, -2.0907294e+00, -7.5266131e-01, 2.0695625e+00, -1.0792188e+00, 1.6366749e-01),
    7: (-0.3373268, 8.7275007e-02, -1.0999753e-01, 6.8631695e-02, -1.6680023e-01, -2.8107764e-01, 6.8153032e-01, 2.2480541e-02, -7.0651015e-01, 2.5808755e-01, 2.6585778e-01, -9.8580788e-02, -1.6127103e-01, 1.3468449e-01, -3.2032601e-02),
    8: (-68.863443, 7.3347958e-02, 4.2003686e-01, -6.989221e-01, 7.2438492e-01, -6.6684552e-01, -4.1350421e-02, 5.3034575e-01, -1.42477e-01, -1.8119421e-01, 3.7160561e-03, 1.1830339e-01, -4.8380689e-02, -4.2420613e-03, 4.3419229e-03),
    9: (-12.82484, 7.1701889e-02, -4.5523855e-01, 2.4549216e+00, -4.4609449e+00, 4.0266189e+00, -1.7480813e+00, -1.5432836e-01, 3.7742231e-01, 2.6786348e-01, -4.1942292e-01, 9.6762815e-02, 7.4484911e-02, -4.4156844e-02, 6.7322824e-03),
    10: (-50.903636, 4.7396724e-01, -5.3054363e-01, -3.4546338e-01, 6.8887468e-01, -7.3567511e-02, -4.814175e-01, 3.9170975e-01, -1.1177914e-01, -4.8850161e-03, 1.6760022e-02, -7.8244145e-03, 1.1921957e-03, 2.6953153e-04, -7.8239632e-05),
    11: (-3.9912659, 1.8156894e-01, -1.2870701e+00, 3.2019363e+00, -4.9074616e+00, 4.5287792e+00, -2.2108812e+00, 1.8588249e-01, 3.747669e-01, -1.8833753e-01, 3.6695665e-02, -9.333662e-03, 5.6310725e-03, -1.6409976e-03, 1.641798e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9513467B2/example-1")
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
