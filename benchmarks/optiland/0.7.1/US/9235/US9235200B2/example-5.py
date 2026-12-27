"""US9235200B2/example-5: miniature camera lens, 6 elements, 2.584 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.584 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.20515, 0.25, (1.63351, 23.63)),  # 1
    (1.97194, 0.284, None),
    (INF, -0.018, None),  # 3: stop
    (2.43954, 0.465, (1.54492, 55.89)),
    (-2.53251, 0.273, None),  # 5
    (-1.96357, 0.25, (1.63351, 23.63)),
    (51.26493, 0.116, None),
    (-4.23525, 0.448, (1.54492, 55.89)),
    (-1.97289, 0.08, None),
    (-3.87904, 0.562, (1.54492, 55.89)),  # 10
    (-0.94287, 0.08, None),
    (1.07983, 0.38, (1.54492, 55.89)),
    (0.50926, 0.527, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.437, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (2.1058079, -1.0460264e-02, 3.7661989e-02, 3.3941097e-01, -9.0450695e-01, 4.3871999e-01, 1.5590898e+00, -2.402964e+00, 8.9385938e-01),
    2: (-3.8852828, 3.2368654e-02, -7.0648048e-02, 1.5668551e+00, -2.0565236e+00, -8.5577531e+00, 3.7421034e+01, -5.3183063e+01, 2.693199e+01),
    4: (-10.0408152, -2.547434e-02, 3.4156395e-01, -9.7986518e-01, 2.0504349e+00, -9.7059908e-01, -4.5336827e+00, 8.3616791e+00, -4.769147e+00),
    5: (-2.8623376, 1.1085741e-02, -2.9341977e-01, 2.0759878e-02, 3.2086033e-01, -3.3937443e-01, -1.7588309e+00, 4.2451708e+00, -3.1457815e+00),
    6: (-7.6497647, -2.3364908e-02, -9.0830733e-01, 1.3656774e+00, -2.6864726e+00, 1.1135075e+00, 9.5164298e+00, -1.6988976e+01, 8.1474674e+00),
    7: (48.971319, 9.930098e-02, -1.4562364e+00, 3.0032312e+00, -2.6890356e+00, 1.1809251e+00, -5.0022254e-01, 5.9909498e-01, -4.6380248e-01),
    8: (7.6721186, 5.3270847e-02, -5.0980471e-01, -6.0238537e-01, 6.0543851e+00, -8.695456e+00, 2.3785652e+00, 3.2139045e+00, -1.8833616e+00),
    9: (-2.4105488, -9.831742e-02, -1.447909e-02, -1.4396622e+00, 3.611475e+00, -1.834938e+00, -8.0611778e-01, -1.1407184e-01, 6.177725e-01),
    10: (-31.898838, -2.5518311e-02, -1.5379737e-01, -1.2118823e-01, 5.4305797e-01, -1.271176e-02, -3.424097e-01, -1.5108362e-01, 1.9886031e-01),
    11: (-1.1075584, -2.0596253e-01, 1.1076707e+00, -1.357256e+00, 3.1532441e-01, 3.4722018e-01, -1.9829287e-02, -1.1977534e-01, 2.811056e-02),
    12: (-3.6367476, -1.346616e-01, -3.0757132e-01, -4.3076854e-02, 4.7451052e-01, -3.840559e-01, 1.4893782e-01, -3.0196171e-02, 2.4156962e-03),
    13: (-2.9416425, 5.9162027e-03, -5.2395045e-01, 5.991811e-01, -2.426036e-01, -3.3032321e-02, 6.601926e-02, -2.3193192e-02, 2.8679642e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235200B2/example-5")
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
