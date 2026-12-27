"""US9709775B2/example-6: miniature camera lens, 6 elements, 3.038 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.038 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.129, None),  # 1: stop
    (1.48353, 0.481, (1.54492, 55.89)),
    (5.8943, 0.218, None),
    (10.23199, 0.262, (1.63351, 23.63)),
    (2.30136, 0.1, None),  # 5
    (3.77092, 0.394, (1.54492, 55.89)),
    (37.33223, 0.233, None),
    (-11.32172, 0.4, (1.54492, 55.89)),
    (-0.97946, 0.102, None),
    (-1.79154, 0.325, (1.63351, 23.63)),  # 10
    (-1.91796, 0.102, None),
    (3.25074, 0.325, (1.54492, 55.89)),
    (0.72407, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.439, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.62872607, -4.6920696e-02, 3.4599541e-01, -9.1824076e-01, 1.7545129e+00, -2.7699361e+00, 3.9521041e+00, -3.7119024e+00, 1.2830653e+00),
    3: (5.8677188, 2.0709156e-02, -3.70487e-01, 1.0966423e+00, -2.4567067e+00, 1.838272e+00, 9.1757492e-01, -2.4939143e+00, 9.6365554e-01),
    4: (-7.0446027, 1.9944048e-02, -5.7401837e-01, 9.3805935e-01, -3.30734e+00, 6.2242496e+00, -5.8987134e+00, 6.556757e-01, 1.8579091e+00),
    5: (-43.792682, 3.5906033e-02, -1.2908121e-01, 1.4400769e+00, -6.5085333e+00, 1.2558552e+01, -1.2587419e+01, 6.0095317e+00, -8.9346778e-01),
    6: (-15.887156, -5.6912036e-02, 4.3448989e-01, -1.6065038e+00, 2.4658366e+00, -1.7982555e-01, -3.6326699e+00, 3.8026544e+00, -1.2559998e+00),
    7: (-50.956685, -1.659977e-01, 1.248073e+00, -6.6097493e+00, 1.8907704e+01, -3.3178733e+01, 3.475807e+01, -1.992858e+01, 4.8680547e+00),
    8: (10.629115, 2.2348265e-02, -3.3317302e-01, 5.7688577e-01, -3.5828067e-01, 1.8918943e-02, -5.7216065e-02, 2.5814616e-03, 3.2722538e-02),
    9: (-3.4290088, -7.0139107e-02, 7.2410019e-02, -4.2539543e-01, 2.1604707e+00, -4.0352538e+00, 4.1215138e+00, -2.2123149e+00, 4.7203674e-01),
    10: (-7.5385747, -4.4118955e-02, 2.4943152e-01, -6.9190473e-02, -1.5949792e-01, -1.1289235e-02, 5.7510037e-02, 5.324158e-02, -3.4841967e-02),
    11: (-30.177268, -1.4653932e-01, 8.3142565e-02, 5.8581337e-02, -5.4434105e-02, -2.781558e-02, 2.7664655e-02, 5.7095066e-04, -2.3676939e-03),
    12: (-10.0748999, -3.6252001e-01, -2.8734485e-01, 5.3460522e-01, -1.2690232e-01, -9.8506193e-02, 5.9999193e-02, -9.2781506e-03, -1.7894119e-04),
    13: (-5.225982, -1.7105206e-01, -5.3611639e-02, 1.8785365e-01, -1.2099698e-01, 1.7083394e-02, 1.4549274e-02, -7.9100825e-03, 1.2884735e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-6")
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
