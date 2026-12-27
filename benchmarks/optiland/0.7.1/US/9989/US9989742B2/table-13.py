"""US9989742B2/table-13: zoom lens, 12 elements, 7.2 to 13.61 mm, f/3.55 to 4.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d2, d9, d21, d23
    1: (7.2, 3.55, 46.0, 5.026, 16.198, 8.506, 2.173175),
    2: (9.2, 3.89, None, 9.224, 9.548, 10.958, 2.173248),
    3: (13.61, 4.67, None, 11.7, 1.6, 16.43, 2.173413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.1413, 2.77199e-04, -1.54599e-06, 1.54168e-08, -7.92362e-11),
    6: (-4.2267, 3.16984e-04, -1.834e-06, 2.26955e-08, -7.17311e-11),
    21: (0.7548, 1.53565e-04, 6.44429e-07, 1.23132e-08, -1.03969e-10),
}  # fmt: skip


def rows(d2, d9, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (41.3436, 4.6806, (1.5168, 63.88)),  # 1
        (45.8639, d2, None),
        (24.1612, 1.6, (1.69412, 53.35)),
        (9.1144, 8.51, None),
        (-195.2351, 1.0, (1.77387, 47.25)),  # 5
        (13.4279, 4.1, None),
        (56.0101, 1.0, (1.49782, 82.57)),
        (13.4601, 3.55, (1.834, 37.18)),
        (103.3689, d9, None),
        (82.5542, 1.35, (1.58144, 40.98)),  # 10
        (-46.0399, 4.29, None),
        (INF, 0.8, None),  # 12: stop
        (14.9939, 2.0, (1.49782, 82.57)),
        (-11.7422, 0.8, (1.744, 44.8)),
        (59.5219, 1.33, None),  # 15
        (16.1639, 0.8, (1.85026, 32.35)),
        (12.1436, 3.15, (1.5168, 63.88)),
        (-18.4745, 4.44, None),
        (101.1717, 4.0, (1.49782, 82.57)),
        (-10.0028, 1.0, (1.77387, 47.25)),  # 20
        (-63.0947, d21, None),
        (INF, 2.79, (1.5168, 64.11)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9989742B2/table-13")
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
