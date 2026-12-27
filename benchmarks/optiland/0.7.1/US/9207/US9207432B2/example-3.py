"""US9207432B2/example-3: miniature camera lens, 5 elements, 4.007 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.007 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.21334, 0.648, (1.544, 55.9)),  # 1
    (15.38696, 0.027, None),
    (INF, 0.044, None),  # 3: stop
    (-11.76608, 0.25, (1.632, 23.4)),
    (3.71918, 0.285, None),  # 5
    (-9.99989, 0.3, (1.632, 23.4)),
    (-7.42341, 0.58, None),
    (-2.11059, 0.421, (1.544, 55.9)),
    (-1.13906, 0.25, None),
    (-6.36895, 0.507, (1.544, 55.9)),  # 10
    (1.78138, 0.312, None),
    (INF, 0.25, (1.517, 64.2)),
    (INF, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.2332814, 2.8123464e-01, -1.3546848e-01, 1.6455427e-01, -1.323684e-01, 1.1375716e-01, -3.4578044e-02),
    2: (-21.0, 3.0173843e-02, 2.3058518e-02, -8.4566594e-02, 2.1420549e-01, -3.8991555e-01, 2.6462935e-01),
    4: (-20.99999, 8.8527938e-02, 1.2603194e-02, -1.338656e-01, 2.0306461e-01, -1.8824947e-01, 1.4414626e-01),
    5: (9.0, 3.9010611e-02, 5.3702546e-01, -2.4959473e+00, 6.9957047e+00, -1.0379952e+01, 6.8480418e+00),
    6: (9.0, -1.087011e-01, -1.8415387e-01, 8.195741e-02, -1.6181153e-01, 5.2433038e-01, -8.017817e-01),
    7: (9.0, -3.0962616e-02, -2.0625171e-01, 3.665323e-01, -4.7068916e-01, 3.7153257e-01, -8.4760207e-02),
    8: (1.7225753, 3.9554427e-02, 5.7339612e-02, -5.407232e-01, 8.4953845e-01, -5.7271158e-01, 1.4967673e-01),
    9: (-5.505628, -2.0224009e-01, 3.2796965e-01, -5.0482271e-01, 4.1469974e-01, -1.5902757e-01, 2.2847865e-02),
    10: (-21.0, -1.004043e-01, 2.0221498e-02, 1.2364193e-02, -6.0221336e-03, 9.8302117e-04, -5.7068337e-05),
    11: (-14.924314, -7.4387761e-02, 2.128163e-02, -6.7549282e-03, 1.3453118e-03, -1.7100034e-04, 1.1201736e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9207432B2/example-3")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
