"""US8902510B2/table-25: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d18, d22
    1: (5.14, 2.8, 46.5, 23.214, 8.541, 0.529619),
    2: (10.01, 4.6, 25.6, 7.158, 14.028, 0.528808),
    3: (14.86, 4.5, 17.6, 1.625, 19.494, 0.52777),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.249e-05, 0.0, 0.0),
    4: (0.0, 3.62e-05, 0.0, 0.0),
    12: (0.0, -5.518e-04, -2.019e-05, 0.0),
    13: (0.0, -4.738e-04, -2.935e-05, 4.923e-07),
    17: (0.0, 4.3e-04, -1.017e-05, 0.0),
    18: (0.0, 8.541e-04, 1.609e-05, 0.0),
}  # fmt: skip


def rows(d8, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (23.83, 1.637, (1.7725, 49.6)),  # 1
        (11.916, 2.427, None),
        (35.08, 1.2, (1.75501, 51.2)),
        (10.97, 2.422, None),
        (54.804, 1.2, (1.72916, 54.7)),  # 5
        (13.355, 4.078, None),
        (19.133, 2.326, (1.84666, 23.8)),
        (56.141, d8, None),
        (INF, 1.0, None),  # 9: stop
        (7.183, 2.148, (1.48749, 70.4)),  # 10
        (61.161, 0.5, None),
        (20.601, 1.697, (1.497, 81.6)),
        (-41.681, 0.262, None),
        (20.23, 2.463, (1.497, 81.6)),
        (-7.342, 1.0, (1.8061, 40.7)),  # 15
        (10.74, 0.61, None),
        (19.1, 1.717, (1.55332, 71.7)),
        (-19.802, d18, None),
        (INF, 0.55, (1.5168, 64.2)),
        (INF, 2.02, None),  # 20
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8902510B2/table-25")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
