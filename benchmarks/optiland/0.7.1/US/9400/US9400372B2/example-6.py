"""US9400372B2/example-6: miniature camera lens, 5 elements, 3.663 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.663 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.51517, 0.637, (1.54488, 54.87)),
    (-11.76718, 0.109, None),
    (-2.48313, 0.256, (1.6335, 23.62)),
    (-14.5068, 0.244, None),  # 5
    (5.35565, 0.25, (1.54488, 54.87)),
    (9.66177, 0.378, None),
    (-2.02767, 0.552, (1.54488, 54.87)),
    (-1.14906, 0.499, None),
    (8.10926, 0.367, (1.54488, 54.87)),  # 10
    (1.27126, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.421, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.83250051, 1.5968496e-01, -1.6740603e+00, 1.2797661e+01, -5.7806303e+01, 1.5513321e+02, -2.5060474e+02, 2.2368776e+02, -4.3257467e+01, -1.3877345e+02, 1.558699e+02, -5.0003358e+01, -1.6599281e+01, 1.1025031e+01),
    3: (9.000018, 3.924384e-02, 5.2780327e-01, -7.8279821e+00, 4.7694492e+01, -1.3363416e+02, 1.024962e+02, 3.204917e+02, -7.9065387e+02, 3.0435157e+02, 1.0184115e+03, -1.5923425e+03, 9.3594478e+02, -2.0556865e+02),
    4: (-4.5615427, 5.4364414e-02, 1.6344342e+00, -2.8278471e+00, -6.3057879e+00, 2.4422102e+01, -2.497908e+01, 9.9869493e+00, -2.1022512e+01, 2.4594839e+01, 4.4056571e+01, -1.0879241e+02, 7.9614829e+01, -2.027284e+01),
    5: (-11.000021, 4.1388154e-01, 1.0277332e-01, -3.0584966e+00, 7.5005252e+00, -8.3504554e+00, 8.3083954e+00, -1.5688821e+01, 1.9524835e+01, -8.4816703e+00, 1.0519964e+00, -4.4289107e+00, 3.7310273e+00, -4.361382e-01),
    6: (3.1329497, 5.2697241e-02, -6.7684835e-02, -1.0206848e+00, -4.3648485e+00, 3.174023e+01, -7.1603009e+01, 7.4744242e+01, -1.501514e+01, -9.7224e+01, 2.3752416e+02, -2.9883735e+02, 1.9711376e+02, -5.33811e+01),
    7: (9.000018, -8.7812518e-02, 2.9300233e-01, -3.812178e-01, -1.008783e+00, -1.9381041e-01, 8.5673776e+00, -1.2060211e+01, 2.1821486e+00, -1.8668807e+00, 1.2491667e+01, -5.1796023e+00, -7.0301048e+00, 4.1996062e+00),
    8: (-0.57354815, -3.0579386e-01, 2.6295064e+00, -1.0736971e+01, 2.8630641e+01, -5.1132346e+01, 5.5297881e+01, -2.0463432e+01, -4.2321495e+01, 1.0603208e+02, -1.4497119e+02, 1.2705392e+02, -6.258741e+01, 1.2872694e+01),
    9: (-1.21959006, 2.8525284e-01, -1.5991355e+00, 5.6670667e+00, -1.2200115e+01, 1.5702001e+01, -1.1856275e+01, 5.5891586e+00, -1.0214927e+00, -5.0042063e+00, 9.9237328e+00, -8.0868956e+00, 3.0930815e+00, -4.5935423e-01),
    10: (9.000009, -3.4513983e-01, 2.0452893e-02, 2.72427e-01, 2.6433317e-02, -2.4526957e-01, 4.7317697e-02, 6.482842e-02, -1.425158e-02, 6.4975002e-03, -1.7370019e-02, 8.5263441e-03, -1.1708239e-03, -1.837793e-05),
    11: (-1.53346421, -6.0975827e-01, 4.147253e-01, 3.9604608e-01, -8.741108e-01, 7.103053e-01, -2.9711008e-01, 7.5894482e-03, 7.9094966e-02, -6.0251693e-02, 2.7247461e-02, -8.4856089e-03, 1.6613093e-03, -1.4864427e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9400372B2/example-6")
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
