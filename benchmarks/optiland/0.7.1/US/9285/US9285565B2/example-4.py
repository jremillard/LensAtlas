"""US9285565B2/example-4: miniature camera lens, 5 elements, 3.679 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.679 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.57014, 0.583, (1.54488, 54.87)),
    (-12.84072, 0.093, None),
    (-2.55409, 0.25, (1.63894, 22.97)),
    (-12.09109, 0.142, None),  # 5
    (2.29218, 0.259, (1.63894, 22.97)),
    (2.1156, 0.493, None),
    (-3.72045, 0.574, (1.54488, 54.87)),
    (-1.24425, 0.449, None),
    (4.67751, 0.25, (1.54488, 54.87)),  # 10
    (1.16961, 0.408, None),
    (INF, 0.214, (1.567, 37.8)),
    (INF, 0.608, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-3.6319278, 3.3694258e-01, -2.0577511e+00, 7.0507902e+00, -1.3918987e+01, 1.9354924e+01, -8.4955474e+00, -6.8067479e+01, 2.2035393e+02, -3.0513463e+02, 1.9337559e+02, -1.5794536e+01, -4.2717224e+01, 1.5727535e+01),
    3: (-32.674581, -1.7334077e-01, 4.3689302e+00, -3.1391425e+01, 1.2103174e+02, -2.706126e+02, 3.3238482e+02, -2.0142956e+02, 2.57556e+02, -9.9260266e+02, 1.8762662e+03, -1.8060739e+03, 8.9114427e+02, -1.8055395e+02),
    4: (-28.939377, 1.437185e-01, 1.0676579e-01, -7.6652752e-01, 2.254861e+00, -2.3425552e+00, -8.9511051e+00, 2.3320179e+01, 2.7103177e+00, -4.6785081e+01, 4.3532123e+00, 8.9132577e+01, -9.1423241e+01, 2.8256714e+01),
    5: (-1.0, 1.274332e-02, 1.0168078e+00, -2.4230067e+00, -1.7877873e+00, 1.7387356e+01, -3.5966557e+01, 4.6405701e+01, -5.6981295e+01, 6.7596285e+01, -5.2442509e+01, 1.5828313e+01, 3.8447521e+00, -2.5045468e+00),
    6: (-5.0, -2.3998677e-01, -2.153705e-02, 9.8172827e-02, 1.3308178e-01, -7.8596574e-01, 5.9966857e-01, 8.5863982e-01, 6.6704973e-02, -1.5455542e+00, -4.0966844e-01, 1.7358936e+00, -7.6552455e-01, 5.4648365e-02),
    7: (-1.0, -1.1659464e-01, -1.4204389e-01, 5.1152534e-01, -2.1014611e+00, 4.5682229e+00, -3.5428311e+00, -1.2645128e+00, 9.8650328e-01, 6.9364549e+00, -8.9302211e+00, 9.687824e-01, 3.5407993e+00, -1.4900839e+00),
    8: (-1.034508409, -3.6339731e-01, 7.4375416e+00, -5.1229989e+01, 1.9933271e+02, -4.9271311e+02, 8.0863087e+02, -8.5587162e+02, 4.4183851e+02, 2.1783056e+02, -6.1270372e+02, 5.1325713e+02, -2.1102013e+02, 3.5607372e+01),
    9: (-0.74757586, 7.3159072e-01, -5.9380391e+00, 2.916476e+01, -7.6054506e+01, 1.0026255e+02, -2.9535786e+01, -1.0222844e+02, 1.521915e+02, -7.5991927e+01, -1.2823181e+01, 3.2358028e+01, -1.4151599e+01, 2.1492798e+00),
    10: (-99.0, -1.77878e-01, 2.3819691e-02, 1.1845099e-02, 7.4806226e-02, -1.2329567e-01, 9.1550073e-02, -1.9526192e-02, -2.2860995e-02, 2.1969947e-02, -8.768916e-03, 1.7579858e-03, -1.2344443e-04, -7.4582198e-06),
    11: (-0.938348987, -7.3878248e-01, 8.7204429e-01, -8.0969055e-01, 9.810197e-01, -1.0944352e+00, 8.0888437e-01, -3.484193e-01, 4.9861034e-02, 3.7816595e-02, -2.9292149e-02, 9.9857011e-03, -1.7847647e-03, 1.3181772e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-4")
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
