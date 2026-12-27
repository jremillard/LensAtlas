"""US8576501B2/example-4: miniature camera lens, 4 elements, 0.753 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.753 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.999, 1.1, (1.883, 40.81)),  # 1
    (3.837, 2.69, None),
    (29.399, 1.0, (1.53048, 55.72)),
    (1.016, 0.799, None),
    (1.962, 1.747, (1.632, 23.41)),  # 5
    (-5.019, 0.64, None),
    (INF, 0.478, None),  # 7: stop
    (4.008, 1.461, (1.53048, 55.72)),
    (-1.098, 0.565, None),
    (INF, 0.5, (1.5168, 47)),  # 10
    (INF, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -5.4043e-03, 4.0794e-05, 5.0085e-05, -3.0399e-06, 0.0),
    4: (-2.0788, 2.474e-01, -1.7754e-01, 5.7603e-02, -6.9424e-03, 0.0),
    5: (0.0, 5.5106e-02, -6.3595e-02, 2.4535e-02, -3.6937e-03, 0.0),
    6: (0.0, 4.9789e-02, -3.3464e-02, 2.1739e-02, -9.4383e-03, 1.9006e-03),
    8: (0.0, -1.2333e-01, 1.7672e-01, -2.1232e-01, 8.5862e-02, 0.0),
    9: (-2.0, -7.5634e-02, 5.8591e-02, -2.2662e-02, 1.3248e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8576501B2/example-4")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
