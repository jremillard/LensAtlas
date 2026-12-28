"""US8736973B2/example-5: zoom lens, 7 elements, 5 to 18.4 mm, f/2.06 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (5.0, 2.06, 34.24, 15.25, 3.04, 2.41),
    2: (11.63, 4.6, 18.43, 4.49, 11.52, 2.23),
    3: (18.4, 5.4, 11.89, 1.51, 20.01, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, 2.09226e-04, 1.70339e-06, -1.19755e-07, 1.3528e-09),
    2: (-2.62077, 1.29671e-03, 1.56574e-05, -9.03408e-07, 1.5365e-08),
    7: (0.0879607, 1.06168e-04, 2.4474e-05, 4.22372e-07, 4.53528e-08),
    8: (-6769.06, 5.74591e-04, -2.28618e-06, 3.8775e-06, -8.81234e-08),
    13: (-43.3148, 4.78756e-04, -5.5854e-05, 5.50432e-06, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (4155.627, 0.5, (1.84954, 40.1)),  # 1
        (5.962, 2.22, None),
        (9.85, 1.7, (1.92286, 18.9)),
        (19.092, d4, None),
        (INF, 0.0, None),  # 5: stop
        (INF, 0.5, None),
        (7.193, 1.81, (1.6935, 53.2)),
        (122.645, 0.55, None),
        (6.306, 1.61, (1.6968, 55.5)),
        (-11.995, 0.5, (1.90366, 31.3)),  # 10
        (4.864, 0.61, None),
        (11.653, 1.01, (1.8061, 40.7)),
        (69.822, 0.8, None),
        (INF, d14, None),
        (11.334, 2.82, (1.60311, 60.6)),  # 15
        (54.008, d16, None),
        (INF, 0.3, None),
        (INF, 0.7, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.43, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736973B2/example-5")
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
