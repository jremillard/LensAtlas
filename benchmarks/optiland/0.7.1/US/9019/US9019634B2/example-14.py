"""US9019634B2/example-14: camera lens, 6 elements, 0.98 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.3963, 1.65018, (1.883, 40.8)),  # 1
    (4.2083, 2.99994, None),
    (27.3125, 1.08708, (1.5339, 55.9)),
    (1.4325, 1.69437, None),
    (-20.3608, 1.87048, (1.6335, 23.6)),  # 5
    (-4.6215, 0.85933, None),
    (INF, 0.22006, None),  # 7: stop
    (3.803, 2.38955, (1.6779, 55.3)),
    (-3.756, 0.43851, None),
    (-2.9681, 0.69014, (1.9229, 18.9)),  # 10
    (10.9073, 0.16461, None),
    (3.3067, 1.8543, (1.5339, 55.9)),
    (-1.9013, 0.0, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 2.19995, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 1.5199344e-03, -4.5767913e-04, -5.9666256e-04, -1.1240736e-04, 2.4188715e-04, -7.4207454e-05),
    4: (-1.0, -1.1380017e-02, -9.8252471e-04, 1.3745292e-03, 3.80519e-03, 8.2004911e-04, -4.8110527e-04),
    5: (-1.0, -8.2955667e-04, -2.8594539e-03, 6.1086088e-04, 1.3165747e-03, 6.4247393e-04, -4.0541629e-06),
    6: (-1.0, -9.8597186e-03, 6.2879381e-03, 8.4179728e-04, -1.1739429e-03, -7.5366509e-04, 6.0273236e-04),
    12: (-1.0, -4.8369955e-03, -4.8874721e-03, 5.8142545e-04, 1.3714685e-03, 5.7983922e-04, -1.3192975e-04),
    13: (-1.0, 9.9848537e-03, 1.3609662e-02, 2.5823992e-03, 1.8445168e-05, 5.5624718e-05, 4.2254966e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9019634B2/example-14")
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
