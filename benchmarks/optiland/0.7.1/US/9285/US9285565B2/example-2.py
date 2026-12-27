"""US9285565B2/example-2: miniature camera lens, 5 elements, 3.733 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.733 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.41353, 0.632, (1.54488, 54.87)),
    (-11.40933, 0.097, None),
    (-1.93387, 0.25, (1.6335, 23.62)),
    (-5.05338, 0.328, None),  # 5
    (11.34348, 0.263, (1.6335, 23.62)),
    (8.61779, 0.386, None),
    (-1.92616, 0.502, (1.54488, 54.87)),
    (-1.07069, 0.431, None),
    (7.92217, 0.36, (1.54488, 54.87)),  # 10
    (1.26713, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.459, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.87107117, -5.3311195e-02, 5.6624473e-01, -2.5071866e+00, 9.8668543e+00, -2.8799029e+01, 4.7723814e+01, -2.1507844e+01, -5.338442e+01, 6.7643836e+01, 3.1286664e+01, -1.0679528e+02, 7.2200833e+01, -1.6267877e+01),
    3: (5.6447224, 5.1173052e-01, -7.9752627e+00, 5.3295148e+01, -1.7114481e+02, 2.5171517e+02, -7.022019e+00, -5.8715639e+02, 1.1306098e+03, -1.5176367e+03, 1.8662661e+03, -1.7275015e+03, 9.2088852e+02, -2.0488939e+02),
    4: (-3.5033952, 3.5649595e-01, 3.9291642e-01, 7.2420888e-01, -1.6792248e+01, 4.9255642e+01, -3.6005053e+01, -6.1233767e+01, 5.1839304e+01, 2.3031691e+02, -4.6907059e+02, 3.3941717e+02, -8.8846601e+01, -1.4296505e-01),
    5: (9.000007, 3.2838932e-01, 7.0484774e-01, -3.1911573e+00, 5.3208112e+00, -5.4526376e+00, 3.6839704e+00, -7.5214966e-01, 8.520225e-01, -3.6337246e-01, -1.7308083e+01, 4.1228846e+01, -3.6036028e+01, 1.1215417e+01),
    6: (3.8278526, 7.0224444e-02, -1.2916657e+00, 4.345954e+00, -1.3271412e+01, 4.0980477e+01, -9.6010817e+01, 1.1030753e+02, 1.6420453e+01, -1.7247297e+02, 1.2000136e+02, 6.0111879e+01, -1.0296197e+02, 3.3397832e+01),
    7: (8.7505685, 8.0808474e-02, -1.2157078e+00, 4.1256298e+00, -9.5411968e+00, 2.2779059e+01, -5.3616225e+01, 7.1768601e+01, -2.1109565e+01, -4.7003498e+01, 2.0162077e+01, 5.4566301e+01, -5.8133333e+01, 1.7023659e+01),
    8: (0.1919473, -4.0945947e-01, 6.0787615e+00, -3.1973532e+01, 8.9196622e+01, -1.2478724e+02, 2.3351449e+01, 1.9663739e+02, -2.93847e+02, 1.4601335e+02, 3.400009e+01, -6.3442271e+01, 2.034547e+01, -1.1410291e+00),
    9: (-1.25014949, 1.8174778e-01, -2.316764e-01, -4.7107059e-01, 5.6916425e+00, -1.924773e+01, 3.146686e+01, -2.5816661e+01, 1.0901298e+01, -9.9862238e+00, 1.7484629e+01, -1.4786229e+01, 5.6931259e+00, -8.3010325e-01),
    10: (4.4387985, -2.49238e-01, 3.1144088e-02, 1.261737e-01, 6.7286034e-02, -2.430772e-01, 1.405253e-01, -1.8155354e-02, 4.5744795e-03, -2.3026224e-03, -5.2752358e-03, 3.3295794e-03, -5.0248986e-04, -7.262457e-06),
    11: (-1.31137825, -5.9324572e-01, 4.8090936e-01, 6.0599769e-02, -2.9369148e-01, 1.65429e-01, -7.4140428e-02, 1.0030541e-01, -9.3323946e-02, 3.383447e-02, 4.7517588e-03, -7.9996271e-03, 2.4765137e-03, -2.63927e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-2")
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
