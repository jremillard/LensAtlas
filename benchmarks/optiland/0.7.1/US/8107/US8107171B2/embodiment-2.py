"""US8107171B2/embodiment-2: zoom lens, 12 elements, 4.1 to 49.2 mm, f/3.32 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.1, 3.32, 44.06, 0.7, 17.68, 0.5, 2.08, 5.85),
    2: (13.85, 4.64, 15.48, 12.38, 4.21, 1.06, 4.34, 10.21),
    3: (49.2, 6.09, 4.44, 28.41, 0.5, 0.7, 16.95, 7.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.20106, 6.85364e-04, 7.17245e-06, -4.3688e-08, 1.0984e-09),
    12: (-0.975517, 3.91334e-05, 3.84575e-06, 2.18563e-08, 2.82694e-07),
    13: (-108.163, -5.59344e-05, 3.70488e-05, -2.66289e-06, 4.33412e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (54.074, 1.0, (1.84666, 23.9)),  # 1
        (32.302, 3.2, (1.497, 81.5)),
        (360.632, 0.2, None),
        (30.037, 2.6, (1.6968, 55.5)),
        (117.051, d5, None),  # 5
        (-208.724, 1.03, (1.85135, 40.1)),
        (5.185, 3.33, None),
        (-99.402, 0.6, (1.804, 46.6)),
        (27.189, 0.2, None),
        (11.929, 1.4, (1.94595, 18)),  # 10
        (39.178, d11, None),
        (7.196, 1.3, (1.58313, 59.4)),
        (-29.56, 1.0, None),
        (INF, 1.0, None),  # 14: stop
        (14.252, 0.6, (1.92286, 18.9)),  # 15
        (7.037, 0.4, None),
        (411.445, 1.2, (1.60311, 60.6)),
        (-7.895, d18, None),
        (-38.702, 0.5, (1.48749, 70.2)),
        (16.344, d20, None),  # 20
        (14.606, 2.0, (1.6968, 55.5)),
        (-27.378, 0.6, (1.84666, 23.9)),
        (186.352, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8107171B2/embodiment-2")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
