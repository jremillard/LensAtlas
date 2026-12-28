"""US7920327B2/table-2: camera lens, 7 elements, 5.52 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.52 / 2.81

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -0.0005032116, -1.566169e-06, -6.296946e-08, -4.131763e-09),
    7: (0.0, -0.0005642369, 2.840627e-05, -6.556837e-06, 6.224282e-07),
    8: (0.0, 0.0003884155, 3.594826e-05, -6.570794e-06, 7.852812e-07),
    13: (0.0, 0.0008177874, -0.0001724223, 9.685148e-06, -2.412672e-07),
    14: (0.0, 0.001718332, -0.0002303302, 1.18136e-05, -2.591639e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (218.5859, 0.7, (1.883, 40.8)),  # 1
    (8.2896, 0.2, (1.5342, 41.7)),
    (6.6458, 2.1, None),
    (12.4028, 1.8, (1.92286, 20.9)),
    (34.087, 18.85, None),  # 5
    (INF, 0.0, None),  # 6: stop
    (5.3761, 1.632, (1.6935, 53.3)),
    (-50.4856, 0.1, None),
    (10.6666, 1.421, (1.83481, 42.7)),
    (-15.4769, 0.403, (1.72825, 28.3)),  # 10
    (3.669, 0.0, None),
    (INF, 5.056, None),
    (27.0918, 1.894, (1.5247, 56.2)),
    (-12.3513, 2.635, None),
    (INF, 0.3, (1.5168, 64.2)),  # 15
    (INF, 1.0, None),
    (INF, 0.5, (1.618, 63.4)),
    (INF, 0.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7920327B2/table-2")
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
