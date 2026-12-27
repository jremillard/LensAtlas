"""US8503093B2/example-6: zoom lens, 7 elements, 4.2 to 17.8 mm, f/2.93 to 7.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.2, 2.93, 39.5, 10.853, 3.649, 1.216),
    2: (8.65, 4.29, None, 3.959, 8.732, 0.974),
    3: (17.8, 7.39, None, 0.604, 18.498, 0.509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.9663, 7.57948e-04, -5.54924e-06, -5.41331e-06, 3.88224e-07),
    4: (4.0, 4.03158e-05, -7.41052e-05, -7.73247e-07, 1.43586e-07),
    6: (-0.1216, -1.77737e-03, -1.44113e-04, -5.7458e-06, 0.0),
    13: (4.5518, 8.74312e-04, -5.8109e-05, 4.65809e-06, -9.31475e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-53.6797, 0.6, (1.72916, 54.61)),  # 1
        (4.407, 1.3, None),
        (10.1496, 1.6, (1.6074, 27)),
        (401.3754, d4, None),
        (INF, -0.2, None),  # 5: stop
        (3.3492, 1.4, (1.6935, 53.18)),
        (-25.3374, 0.35, None),
        (15.8658, 0.4, (1.72825, 28.38)),
        (2.6358, 0.5, None),
        (6.2878, 1.0, (1.7725, 49.62)),  # 10
        (15.4609, d11, None),
        (19.2128, 1.8, (1.5311, 55.91)),
        (-11.7544, d13, None),
        (-16.9195, 0.6, (1.68893, 31.16)),
        (-29.7442, 0.303, None),  # 15
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.2, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-6")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
