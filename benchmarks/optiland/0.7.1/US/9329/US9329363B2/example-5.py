"""US9329363B2/example-5: miniature camera lens, 5 elements, 3.815 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.815 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.07257, 0.743, (1.54488, 54.87)),
    (-3.0078, 0.1, None),
    (-8.40369, 0.25, (1.63351, 23.63)),
    (4.00004, 0.559, None),  # 5
    (-1.78418, 0.65, (1.54488, 54.87)),
    (-0.95545, 0.1, None),
    (-8.30585, 0.397, (1.63351, 23.63)),
    (-10.11777, 0.198, None),
    (10.65146, 0.378, (1.54488, 54.87)),  # 10
    (1.24681, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-10.2025569, -3.5990526e-02, 9.141155e-01, -2.9799887e+00, 4.4354086e+00, -3.3838361e+00, 9.1849741e-01),
    3: (6.9517335, -5.6984996e-02, 3.0019403e-01, -2.0988416e+00, 4.3150532e+00, -3.7779373e+00, 1.2297056e+00),
    4: (9.950525, 5.1905829e-02, 4.5746229e-02, -1.2710359e+00, 2.4020925e+00, -1.539532e+00, 3.5339965e-01),
    5: (-21.000005, 2.1308376e-01, -3.3815339e-01, 5.0457693e-01, -7.3338421e-01, 6.8904497e-01, -2.1124122e-01),
    6: (-3.4312215, -5.032244e-02, 1.1694075e-02, 2.7478187e-01, -3.4423354e-01, 1.8545251e-01, -4.687914e-02),
    7: (-3.7486234, -2.1497871e-01, 2.2122702e-01, 5.332525e-02, -2.5497961e-01, 2.8402806e-01, -1.0372649e-01),
    8: (-20.999995, 1.5639684e-01, -3.1230146e-01, 3.8832257e-01, -3.139604e-01, 1.3494397e-01, -2.2825654e-02),
    9: (12.398206, 2.0843601e-02, -1.522193e-01, 3.055313e-01, -2.6634977e-01, 1.0547833e-01, -1.550625e-02),
    10: (10.470652, -1.4184505e-01, -8.7702897e-02, 3.0658147e-01, -2.2762705e-01, 7.2947256e-02, -8.8450707e-03),
    11: (-5.1357361, -2.1937131e-01, 2.2814255e-01, -1.0731934e-01, 2.5055014e-02, -2.3520886e-03, -4.1631829e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329363B2/example-5")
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
