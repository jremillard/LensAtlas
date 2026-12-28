"""US7492524B2/example-1: zoom lens, 18 elements, 16.4 to 83 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d25, d31
    1: (16.4, 3.6, 2.17905, 19.76656, 7.69778, 38.57713),
    2: (24.2, 4.5, 9.29038, 12.67294, 4.92538, 47.10464),
    3: (83, 5.7, 35.23893, 1.20078, 1, 73.28825),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    6: (16.1808, 4.0784e-05, -1.4707e-07, 1.7349e-10, 3.5061e-12, -2.4029e-14, 5.1556e-17),
    21: (1.7193, 3.1743e-05, 8.2233e-08, 0.0, 0.0, 0.0, 0.0),
    31: (5.4334, 1.6503e-05, -5.2706e-09, 5.365e-10, -5.2969e-12, 2.0134e-14, -1.8195e-17),
}


def rows(d5, d14, d25, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (171.726, 2.0, (1.84666, 23.8)),  # 1
        (58.558, 6.221, (1.772499, 49.6)),
        (826.359, 0.1, None),
        (46.796, 4.36, (1.804, 46.6)),
        (102.445, d5, None),  # 5
        (372.183, 0.2, (1.55389, 38.1)),
        (93.131, 1.2, (1.834807, 42.7)),
        (11.766, 6.314, None),
        (-27.242, 1.2, (1.834807, 42.7)),
        (47.86, 0.49, None),  # 10
        (34.246, 3.715, (1.84666, 23.8)),
        (-26.693, 0.635, None),
        (-19.148, 1.2, (1.834, 37.2)),
        (-39.779, d14, None),
        (INF, 1.0, None),  # 15: stop
        (-425.372, 2.224, (1.48749, 70.4)),
        (-19.527, 0.1, None),
        (18.849, 3.279, (1.48749, 70.4)),
        (-22.378, 1.0, (1.882997, 40.8)),
        (-117.992, 2.5, None),  # 20
        (-28.515, 0.15, (1.55389, 38.1)),
        (-30.597, 1.0, (1.834807, 42.7)),
        (19.08, 2.431, (1.72825, 28.5)),
        (-100.146, 2.0, None),
        (INF, d25, None),  # 25
        (32.711, 4.269, (1.84666, 23.8)),
        (19.344, 7.251, (1.49782, 82.5)),
        (-28.413, 0.2, None),
        (-197.723, 3.007, (1.49782, 82.5)),
        (-31.076, 2.0, (1.766098, 46.6)),  # 30
        (-54.725, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7492524B2/example-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
