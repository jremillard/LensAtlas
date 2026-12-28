"""US9958654B2/data-6: zoom lens, 10 elements, 2.77 to 13.44 mm, f/1.69 to 1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (2.77, 1.69, 29.62, 0.5, 6.95, 2.11, 2.88),
    2: (7.13, 1.84, 12.46, 4.5, 2.95, 1.35, 3.64),
    3: (13.44, 1.75, 6.69, 6.75, 0.7, 1.76, 3.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.48044e-03, -2.76028e-05, -1.12491e-05, 3.42769e-07),
    16: (0.0, -1.25215e-03, 1.54876e-04, -3.90152e-05, 7.59898e-06),
    17: (0.0, 1.46625e-03, 1.86929e-04, -5.88336e-05, 1.03057e-05),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (25.889, 0.6, (1.95906, 17.5)),  # 1
        (12.411, 0.41, None),
        (13.052, 2.52, (1.72916, 54.7)),
        (135.45, 0.15, None),
        (11.165, 1.88, (1.91082, 35.3)),  # 5
        (37.394, d6, None),
        (37.584, 0.35, (1.83481, 42.7)),
        (3.744, 1.94, None),
        (-9.743, 0.3, (1.59522, 67.7)),
        (6.983, 0.6, None),  # 10
        (7.029, 0.8, (1.95906, 17.5)),
        (15.544, d12, None),
        (INF, 0.0, None),  # 13: stop
        (3.84, 1.79, (1.6935, 53.2)),
        (4.127, d15, None),  # 15
        (6.158, 1.54, (1.6935, 53.2)),
        (-6.88, 0.73, None),
        (-11.247, 0.3, (1.95906, 17.5)),
        (12.353, 1.56, (1.7725, 49.6)),
        (-7.805, d20, None),  # 20
        (INF, 0.8, (1.51, 60)),
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-6")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
