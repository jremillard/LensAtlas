"""US9709775B2/example-4: miniature camera lens, 6 elements, 3.105 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.105 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.48099, 0.481, (1.54492, 55.89)),
    (4.94421, 0.23, None),
    (9.29797, 0.262, (1.63351, 23.63)),
    (2.19497, 0.1, None),  # 5
    (2.66541, 0.394, (1.54492, 55.89)),
    (9.54136, 0.244, None),
    (-5.96433, 0.4, (1.54492, 55.89)),
    (-0.93455, 0.1, None),
    (-2.59033, 0.386, (1.63351, 23.63)),  # 10
    (-2.75829, 0.109, None),
    (3.57397, 0.275, (1.54492, 55.89)),
    (0.76071, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.466, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.6826721, -3.0420014e-02, 2.2757069e-01, -5.3704539e-01, 1.3741545e+00, -3.1072808e+00, 4.5903344e+00, -3.3798052e+00, 7.0092364e-01),
    3: (4.9323098, 2.5420361e-02, -3.9399579e-01, 1.1397057e+00, -2.3521044e+00, 1.5059811e+00, 1.0583415e+00, -2.0930058e+00, 5.7676159e-01),
    4: (1.4946575, 2.8762921e-02, -7.1419203e-01, 1.4823769e+00, -4.2666602e+00, 7.0222458e+00, -6.0809649e+00, 6.100025e-01, 1.7517826e+00),
    5: (-44.070224, 4.6235341e-02, -3.6060442e-01, 2.2994838e+00, -8.4585734e+00, 1.5817045e+01, -1.6687192e+01, 9.145099e+00, -1.8754609e+00),
    6: (-17.395924, -7.8594957e-02, 3.3618018e-01, -1.0874646e+00, 1.8062409e+00, -3.5503104e-01, -2.4394766e+00, 2.6508981e+00, -8.7790978e-01),
    7: (-29.156019, -1.8181767e-01, 1.3011575e+00, -7.1381386e+00, 2.1548138e+01, -3.8898595e+01, 4.1490311e+01, -2.4201929e+01, 5.9566435e+00),
    8: (-38.630084, 2.1928674e-02, -4.2278662e-01, 7.0833815e-01, -2.1403138e-01, -8.5207306e-02, -1.2601141e-01, 1.7612538e-02, 3.9483575e-02),
    9: (-3.5857888, -1.3677978e-01, 1.6262346e-01, -5.4230016e-01, 2.0620909e+00, -3.3918067e+00, 3.4541198e+00, -1.9935105e+00, 4.6367046e-01),
    10: (-6.9858733, -1.0363928e-01, 2.9090961e-01, 2.6484055e-02, -2.8948681e-01, -5.5901445e-02, 1.3922337e-01, 5.8223045e-02, -4.9757008e-02),
    11: (-51.000009, -1.0697421e-01, 4.5141069e-02, 1.1969313e-02, -1.8399287e-02, -6.5145623e-03, 1.1524681e-02, -8.6265817e-04, -7.9851941e-04),
    12: (-12.787918, -3.2223544e-01, -2.5615398e-01, 4.4277431e-01, -8.5950022e-02, -7.7588245e-02, 3.952454e-02, -5.4481564e-03, -1.2011366e-05),
    13: (-5.0539689, -1.7516243e-01, -8.7228759e-02, 2.4665066e-01, -1.5058826e-01, 1.3916903e-02, 2.1549325e-02, -9.6268578e-03, 1.3515955e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-4")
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
