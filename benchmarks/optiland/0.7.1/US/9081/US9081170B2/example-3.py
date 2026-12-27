"""US9081170B2/example-3: zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d21, d24
    1: (3.8, 1.8, 38.29, 0.75, 22.47, 10.45, 1.73, 3.46, 5.22),
    2: (9.51, 2.69, None, 9.9, 13.33, 6.7, 5.48, 5.51, 3.18),
    3: (38.0, 3.0, None, 20.72, 2.5, 2.33, 9.86, 4.17, 4.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.201319, -6.62594e-05, 3.81953e-06, -8.8787e-08),
    13: (0.00128488, -1.06484e-04, 3.28848e-07, -5.96025e-09),
    14: (3.61267, 1.53763e-04, 4.38509e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (69.055, 1.35, (1.84666, 23.9)),  # 1
        (29.662, 4.59, (1.60311, 60.6)),
        (-302.015, 0.18, None),
        (24.67, 2.4, (1.7725, 49.6)),
        (67.257, d5, None),  # 5
        (-186.802, 0.8, (1.85135, 40.1)),
        (6.995, 3.23, None),
        (-18.143, 0.55, (1.6968, 55.5)),
        (39.328, 0.93, None),
        (21.495, 1.55, (1.94595, 18)),  # 10
        (2692.752, d11, None),
        (INF, d12, None),  # 12: stop
        (9.678, 4.44, (1.58313, 59.4)),
        (-29.078, 1.42, None),
        (49.086, 0.55, (1.76182, 26.5)),  # 15
        (8.834, 0.67, None),
        (12.749, 2.75, (1.59282, 68.6)),
        (-22.958, d18, None),
        (-34.276, 0.65, (1.65844, 50.9)),
        (11.509, 0.9, (1.94595, 18)),  # 20
        (14.671, d21, None),
        (12.682, 0.5, (2.00272, 19.3)),
        (7.479, 2.91, (1.804, 46.6)),
        (-39.827, d24, None),
        (INF, 1.8, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9081170B2/example-3")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
