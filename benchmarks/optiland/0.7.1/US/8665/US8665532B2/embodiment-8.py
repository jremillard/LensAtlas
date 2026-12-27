"""US8665532B2/embodiment-8: zoom lens, 10 elements, 5.549 to 37.08 mm, f/3.41 to 6.41. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.5488, 3.40608, 37.3716, 0.33, 10.7483, 5.4943, 4.1884, 0.491272),
    2: (14.3188, 4.8413, None, 5.9905, 5.068, 12.5376, 3.2396, 0.45433),
    3: (37.08, 6.4118, None, 11.5402, 0.89, 19.3851, 2.5778, 0.460966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 1.45707e-05, -7.0414e-08, 1.09527e-08, -4.93604e-10, 8.96549e-12, -5.91168e-14),
    6: (0.0, -2.15651e-04, -2.09617e-05, 2.17302e-06, 6.08565e-09, -1.54598e-08, 7.0004e-10),
    14: (0.0, -3.13441e-03, -1.14529e-04, -2.39648e-06, -2.4994e-07, 0.0, 0.0),
    18: (0.0, 4.31871e-04, 1.23307e-05, -2.3629e-06, 6.25471e-08, 0.0, 0.0),
    19: (0.0, 7.27222e-04, -1.13146e-05, -2.24735e-06, 7.23141e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (15.5542, 0.65, (1.84666, 23.8)),  # 1
        (11.4698, 0.01, (1.56732, 42.8)),
        (11.4698, 3.3555, (1.58332, 59.1)),
        (-163.3277, d4, None),
        (-236.2939, 0.3, (1.52996, 55.8)),  # 5
        (4.5774, 2.8117, None),
        (-12.2261, 0.3, (1.816, 46.6)),
        (16.8916, 0.4947, None),
        (12.5707, 0.8451, (1.92286, 20.9)),
        (INF, d10, None),  # 10
        (INF, 0.3, None),  # 11: stop
        (4.3667, 1.9024, (1.497, 81.6)),
        (-249.2922, 0.1, None),
        (7.9073, 1.2134, (1.52996, 55.8)),
        (-9.4461, 0.1, None),  # 15
        (-32.4283, 0.4, (1.58387, 30.9)),
        (3.9884, d17, None),
        (19.9185, 1.3776, (1.52996, 55.8)),
        (-28.6646, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-8")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
