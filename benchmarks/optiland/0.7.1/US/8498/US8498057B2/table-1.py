"""US8498057B2/table-1: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.2 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.2, 42.5, 16.683, 2.88, 3.631, 0.588173),
    2: (10.3, 4.9, 21.9, 5.948, 10.19, 2.574, 0.583846),
    3: (22.7, 6.6, 10.2, 0.468, 22.84, 1.8, 0.572112),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.595e-05, -3.901e-06, 3.832e-07, -6.623e-09),
    4: (0.0, -3.23e-04, -8.712e-06, 5.671e-07, -1.337e-08),
    9: (0.0, -1.422e-03, 9.709e-05, -4.081e-05, 2.999e-06),
    10: (0.0, -1.198e-04, 4.058e-04, -1.218e-04, 1.145e-05),
    11: (0.0, 5.009e-04, -6.443e-05, 4.986e-06, -1.21e-07),
    12: (0.0, 1.104e-03, -1.069e-04, 7.053e-06, -1.577e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-129.549, 0.7, (1.72916, 54.7)),  # 1
        (6.809, 1.699, None),
        (13.132, 2.021, (1.6355, 23.9)),
        (44.831, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.854, 2.43, (1.883, 40.8)),
        (-13.731, 0.6, (1.92286, 20.9)),
        (38.64, 0.1, None),
        (6.76, 1.0, (1.60641, 27.2)),
        (3.7, d10, None),  # 10
        (94.241, 1.799, (1.54358, 55.7)),
        (-10.707, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8498057B2/table-1")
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
