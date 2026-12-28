"""US9897788B2/example-4: lens with several focus positions, 13 elements, 11.33 to 11.47 mm, f/4.11
to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d2, d4, d21, d24
    1: (11.33, 4.11, 62.36, 6.64, 11.05, 0.15, 38.9),
    2: (11.47, 4.12, 62.08, 7.51, 10.17, 0.65, 38.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.418459, -6.54388e-05, 1.10873e-07, -1.68832e-10, 8.04951e-14, 0.0),
    4: (-0.924148, -2.90983e-05, -5.03583e-07, 3.75137e-09, -1.63301e-11, 3.81951e-14),
    22: (0.0, -8.79608e-06, 2.1662e-07, 1.37771e-09, -4.20297e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d21, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (35.472, 1.5, (1.7725, 49.6)),  # 1
        (20.529, d2, None),
        (16.217, 2.0, (1.58313, 59.4)),
        (7.495, d4, None),
        (19.913, 1.2, (1.497, 81.5)),  # 5
        (10.53, 7.2, None),
        (-27.317, 1.0, (1.497, 81.5)),
        (18.279, 0.59, None),
        (17.002, 4.25, (1.801, 35)),
        (-241.553, 1.38, None),  # 10
        (INF, 1.0, None),
        (21.986, 3.71, (1.65412, 39.7)),
        (-24.055, 0.8, (1.84666, 23.9)),
        (147.424, 6.78, None),
        (INF, 1.5, None),  # 15: stop
        (22.64, 0.8, (1.83481, 42.7)),
        (6.462, 6.44, (1.6398, 34.5)),
        (-6.327, 0.8, (1.91082, 35.3)),
        (-50.287, 0.15, None),
        (83.033, 4.53, (1.497, 81.5)),  # 20
        (-9.546, d21, None),
        (-59.69, 0.8, (1.854, 40.4)),
        (15.071, 5.97, (1.497, 81.5)),
        (-16.9, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9897788B2/example-4")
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
