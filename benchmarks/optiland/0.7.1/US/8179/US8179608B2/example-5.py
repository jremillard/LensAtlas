"""US8179608B2/example-5: zoom lens, 12 elements, 7.2 to 71.01 mm, f/3.1 to 5.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d11, d13, d22, d25
    1: (7.2, 3.1, 0.89, 4.95, 17.56, 4.95, 7.13),
    2: (11.77, 3.56, 3.21, 2.47, 12.19, 8.13, 9.29),
    3: (71.01, 5.56, 11.45, 0.81, 1.3, 24.33, 3.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.0442, -2.74642e-05, -5.52019e-07, 5.08695e-08, -8.09891e-10),
    14: (-0.336757, -4.19316e-05, -8.29043e-07, 1.91167e-10, 0.0),
    19: (-0.737139, -8.5852e-05, 3.73678e-06, -2.43327e-07, 7.09292e-09),
    23: (-4.08726, 7.05771e-05, -4.11534e-07, 1.38957e-08, -2.28389e-10),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (52.929, 1.25, (1.84666, 23.8)),  # 1
        (22.5, 4.17, (1.59201, 67)),
        (-117.92, 0.08, None),
        (18.978, 3.29, (1.7725, 49.6)),
        (74.348, d5, None),  # 5
        (-498.733, 0.75, (1.883, 40.8)),
        (7.938, 2.81, None),
        (-14.878, 1.0, (1.804, 46.6)),
        (19.752, 0.25, None),
        (16.652, 1.54, (1.94595, 18)),  # 10
        (-121.1, d11, None),
        (INF, 8.75, (1.834, 37.2)),
        (INF, d13, None),
        (7.607, 3.04, (1.58913, 61.1)),
        (-49.525, 0.27, None),  # 15
        (-121.025, 0.55, (1.8061, 33.3)),
        (13.127, 1.68, None),
        (INF, 1.17, None),  # 18: stop
        (12.568, 2.76, (1.497002, 81.6)),
        (-42.076, 5.77, None),  # 20
        (-6.007, 0.75, (1.7432, 49.3)),
        (-9.612, d22, None),
        (20.145, 3.03, (1.6935, 53.2)),
        (-17.946, 0.6, (1.84666, 23.9)),
        (-41.013, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8179608B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
