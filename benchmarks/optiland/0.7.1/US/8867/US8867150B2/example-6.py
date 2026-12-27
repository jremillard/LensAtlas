"""US8867150B2/example-6: miniature camera lens, 5 elements, 3.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.77 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.137, 0.65, (1.5447, 56.2)),  # 1
    (-11.447, 0.02, None),
    (INF, 0.08, None),  # 3: stop
    (3.283, 0.3, (1.632, 23.4)),
    (1.559, 0.36, None),  # 5
    (5.478, 0.53, (1.5447, 56.2)),
    (24.978, 0.41, None),
    (-5.121, 0.73, (1.5447, 56.2)),
    (-0.971, 0.09, None),
    (-28.553, 0.62, (1.5447, 56.2)),  # 10
    (1.05, 0.71, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.289727, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.22165, -1.0859e-02, 8.9456e-03, -2.9297e-02, 2.608e-02, -1.1593e-02, -1.2157e-03),
    2: (40.843, -2.7912e-02, 1.6894e-01, -3.4707e-01, 3.8769e-01, -2.6521e-01, 7.7919e-02),
    4: (-27.317, -5.7059e-02, 2.7224e-01, -3.9357e-01, 2.2796e-01, -4.1411e-02, -5.1043e-04),
    5: (-5.5483, -1.1223e-02, 1.5228e-01, -1.3814e-01, 3.3879e-02, -3.595e-02, 3.8885e-02),
    6: (22.326, -9.9043e-02, -1.625e-02, 9.8872e-02, -1.3905e-01, 1.2398e-01, -4.9538e-02),
    7: (14.241, -6.1996e-02, 9.1952e-03, -3.5324e-02, 2.0952e-02, 7.1321e-03, -2.7123e-03),
    8: (9.5938, 1.4278e-02, 7.4193e-03, -1.292e-02, -2.7437e-03, 4.5354e-03, -5.7718e-04),
    9: (-4.0406, -7.3266e-02, 4.93e-02, -4.0822e-03, 1.4848e-05, -9.0735e-04, 1.8854e-04),
    10: (-4732.3, -1.1085e-01, 3.6082e-02, -7.8109e-04, -1.2033e-03, 1.8676e-04, -8.2517e-06),
    11: (-7.0991, -6.5281e-02, 1.9294e-02, -4.4638e-03, 5.37e-04, -2.4007e-05, 2.6075e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867150B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
