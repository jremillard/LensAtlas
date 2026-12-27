"""US9568711B2/example-5: miniature camera lens, 5 elements, 4.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (1.5636, 0.52, (1.54488, 54.87)),
    (-5.5484, 0.05, None),
    (43.0019, 0.31, (1.63351, 23.63)),
    (2.8667, 0.54, None),  # 5
    (-43.1588, 0.31, (1.63351, 23.63)),
    (8.3287, 0.28, None),
    (-2.4781, 1.03, (1.54488, 54.87)),
    (-1.306, 0.3, None),
    (8.6543, 0.35, (1.54488, 54.87)),  # 10
    (1.4376, 0.61, None),
    (INF, 0.34, (1.567, 37.8)),
    (INF, 0.51, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.22106787, -4.7479009e-02, 4.9472455e-01, -3.2673665e+00, 2.0657354e+01, -1.0771388e+02, 4.1471883e+02, -1.1511174e+03, 2.3265038e+03, -3.4558374e+03, 3.7541017e+03, -2.9062541e+03, 1.5160996e+03, -4.7608915e+02, 6.7733294e+01),
    3: (-51.205345, -6.2295247e-02, 4.7552775e-01, -7.6325443e-01, -8.2407301e-01, 4.4728832e+00, -4.5010214e+00, -1.8948837e+00, 4.6005521e+00, -6.3863052e-01, 3.5440722e+00, -1.2498179e+01, 1.2372184e+01, -4.9116116e+00, 6.2806202e-01),
    4: (93.975404, -1.1004176e-02, 1.185042e-01, -3.6141071e-01, 5.495679e+00, -4.2982674e+01, 1.861491e+02, -5.26035e+02, 1.0535491e+03, -1.546641e+03, 1.6648914e+03, -1.2784153e+03, 6.6040109e+02, -2.0471803e+02, 2.8643522e+01),
    5: (-0.950403651, 3.7579011e-02, -4.216841e-01, 1.2522031e+00, -2.307515e+00, 9.3337887e-01, 4.1412715e+00, -6.3553808e+00, 1.9013566e+00, 1.1985057e-01, 3.8732049e+00, -3.8458387e+00, -9.9640353e-01, 2.5284677e+00, -9.0486274e-01),
    6: (-6500567.5, -9.6003061e-02, 4.141248e-01, -2.286899e+00, 3.8390546e+00, -1.3473772e+00, -5.8290281e+00, 9.0843136e+00, -2.0271869e+00, -3.0400988e+00, -2.5324898e+00, 7.0799512e+00, -4.2806139e+00, 1.2803285e+00, -4.8032618e-01),
    7: (60.807516, 2.5319802e-02, -3.9245775e-01, 2.3880922e+00, -1.4258939e+01, 5.7256139e+01, -1.657735e+02, 3.5347866e+02, -5.5582586e+02, 6.4212125e+02, -5.3717061e+02, 3.1597882e+02, -1.2365892e+02, 2.8925276e+01, -3.1308707e+00),
    8: (-0.952067969, -1.7538014e-02, 1.4852538e-01, 3.8518716e-01, -3.7759798e+00, 1.4875115e+01, -3.9123672e+01, 7.3013593e+01, -1.0005208e+02, -1.0135944e+02, -7.4783387e+01, 3.9197691e+01, -1.391634e+01, 2.9295298e+00, -2.2904129e-01),
    9: (-1.5462111, -3.5894889e-02, 3.7282934e-01, -6.1413296e-01, 2.4652345e+00, -8.7946384e+00, 2.0277723e+01, -3.2585948e+01, 3.8299017e+01, -3.3287007e+01, 2.1095256e+01, -9.4263319e+00, 2.8009064e+00, -4.9514387e-01, 3.9331724e-02),
    10: (-0.62214592, -5.7090961e-02, 1.7278362e-01, -7.1388819e-01, 1.8420555e+00, -3.7799211e+00, 6.0445732e+00, -7.1872859e+00, 6.2265456e+00, -3.8872444e+00, 1.723012e+00, -5.2753498e-01, 1.059009e-01, -1.2532584e-02, 6.6277847e-04),
    11: (-0.86827419, 3.9518774e-02, -7.611288e-01, 1.0890049e+00, -1.2032001e+00, 1.5575984e+00, -2.0989216e+00, 2.2578305e+00, -1.7737522e+00, 1.0006571e+00, -4.012607e-01, 1.1181827e-01, -2.0643608e-02, 2.2764249e-03, -1.132754e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9568711B2/example-5")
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
