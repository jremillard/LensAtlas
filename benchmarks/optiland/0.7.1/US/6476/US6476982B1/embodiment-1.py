"""US6476982B1/embodiment-1: camera lens, 4 elements, 5.7 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # the stop is 0.66 in front of it, no result depends on that
EPD = 5.7 / 2.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    4: (-23.8604, -0.0409849, 0.00616592, 0.0, 0.0),
    5: (-7.38406, -0.0381281, 0.00504072, 0.000607261, 6.88523e-05),
    6: (2.25228, -0.0353667, 0.00203259, 6.85038e-05, -3.86813e-05),
    7: (-11.5784, -0.00498743, -0.00264256, 0.000374355, -2.29586e-05),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.663, 1.56, (1.835, 42.98)),  # 1: stop
    (-3.704, 0.81, (1.74077, 27.76)),
    (4.756, 0.64, None),
    (-3.704, 1.21, (1.49241, 57.93)),
    (-2.503, 0.03, None),  # 5
    (4.599, 1.24, (1.49241, 57.93)),
    (3.336, 0.69, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6476982B1/embodiment-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
