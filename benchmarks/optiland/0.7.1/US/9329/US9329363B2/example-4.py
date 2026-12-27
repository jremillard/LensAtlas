"""US9329363B2/example-4: miniature camera lens, 5 elements, 3.877 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.877 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.035, None),  # 1: stop
    (1.95703, 0.8, (1.54488, 54.87)),
    (-2.98554, 0.1, None),
    (-6.86179, 0.267, (1.63351, 23.63)),
    (4.42084, 0.491, None),  # 5
    (-1.46851, 0.495, (1.54488, 54.87)),
    (-1.046, 0.104, None),
    (-38.65402, 0.47, (1.63351, 23.63)),
    (-39.24884, 0.176, None),
    (8.61549, 0.539, (1.54488, 54.87)),  # 10
    (1.49493, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.54, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.5628238, 6.5809506e-05, 8.3741444e-01, -2.786105e+00, 4.0739611e+00, -2.9639653e+00, 7.3680896e-01),
    3: (6.724518, -3.6925249e-02, 3.1350828e-01, -2.1349955e+00, 4.2438681e+00, -3.6361367e+00, 1.1782521e+00),
    4: (-14.232516, 7.4553694e-02, 6.4734239e-02, -1.4314578e+00, 2.6487505e+00, -1.7294823e+00, 4.1662066e-01),
    5: (-21.00001, 2.2013896e-01, -3.4522705e-01, 5.4780515e-01, -8.3625802e-01, 7.8516831e-01, -2.3116403e-01),
    6: (-2.6547821, -4.3510369e-02, 1.3459434e-02, 4.3218524e-01, -6.0559181e-01, 3.6011428e-01, -9.8393621e-02),
    7: (-4.5321781, -2.7455675e-01, 3.017938e-01, 9.7120252e-02, -3.6858206e-01, 4.1360757e-01, -1.6556455e-01),
    8: (5.4312507, 1.7181383e-01, -3.7181693e-01, 4.7744717e-01, -3.963072e-01, 1.7673015e-01, -3.130684e-02),
    9: (10.87656, 1.6370683e-02, -1.7251575e-01, 3.5640187e-01, -3.1775946e-01, 1.2882921e-01, -1.9495706e-02),
    10: (7.4383103, -1.5895486e-01, -9.851495e-02, 3.5270913e-01, -2.6657744e-01, 8.7252496e-02, -1.086363e-02),
    11: (-5.5801761, -2.0711001e-01, 2.0908342e-01, -9.7984744e-02, 2.347996e-02, -2.2144155e-03, -7.5807955e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-4")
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
