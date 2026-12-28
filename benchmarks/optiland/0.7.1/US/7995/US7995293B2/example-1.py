"""US7995293B2/example-1: camera lens, 4 elements, 2.79 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.79 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.77, 0.33, (1.515, 56.4)),  # 1
    (INF, 0.3, (1.52, 62)),  # 2: stop
    (INF, 0.07, (1.515, 56.4)),
    (1.908, 0.3, None),
    (-2.62, 0.07, (1.569, 34.7)),  # 5
    (INF, 1.02, (1.52, 62)),
    (INF, 0.39, (1.569, 34.7)),
    (24.629, 0.22, None),
    (INF, 0.5, (1.507, 63.4)),
    (INF, -0.004972, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.62302, 4.894e-02, 3.2533e+00, -2.8727e+01, 1.4281e+02, -3.485e+02, 3.4181e+02),
    4: (-0.24858, 3.0053e-01, -1.1872e+00, 1.6377e+01, -3.4224e+01, -7.5121e+01, 5.4825e+02),
    5: (5.2086, -1.2015e+00, 1.0311e+01, -9.5679e+01, 4.6605e+02, -1.2393e+03, 1.2637e+03),
    8: (50.0, -7.9958e-02, 1.9777e-02, -3.3745e-02, 1.5522e-02, -3.0347e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7995293B2/example-1")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
print(json.dumps(out))
