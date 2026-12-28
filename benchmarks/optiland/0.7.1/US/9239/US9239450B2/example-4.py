"""US9239450B2/example-4: zoom lens, 11 elements, 4.02 to 27.19 mm, f/2.88 to 3.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d13, d15
    1: (4.02, 2.88, 33.24, 1.07, 18.41, 3.0, 1.21),
    2: (8.06, 3.04, 16.25, 9.02, 10.46, 2.49, 1.72),
    3: (27.19, 3.18, 3.79, 18.73, 0.75, 2.06, 2.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.496355, -4.23131e-04, 3.9521e-07, -1.9988e-07),
    15: (-9.13571, 4.03772e-04, 6.01677e-06, 8.53314e-07),
    16: (248.49, 1.83299e-04, -2.27922e-05, 1.20584e-05),
    17: (-0.419812, -2.15403e-04, 6.62333e-06, 7.81993e-06),
}  # fmt: skip


def rows(d5, d10, d13, d15):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (37.272, 1.19, (1.92286, 18.9)),  # 1
        (21.883, 3.17, (1.713, 53.9)),
        (74.166, 0.17, None),
        (25.034, 2.23, (1.883, 40.8)),
        (69.463, d5, None),  # 5
        (489.519, 0.68, (2.001, 29.1)),
        (8.354, 2.88, None),
        (-36.02, 0.56, (1.70154, 41.2)),
        (9.759, 2.38, (1.94595, 18)),
        (49.874, d10, None),  # 10
        (8.153, 0.68, (1.84666, 23.9)),
        (7.26, 1.79, None),
        (INF, d13, None),  # 13: stop
        (6.907, 4.82, (1.76802, 49.2)),
        (-14.216, d15, None),  # 15
        (-48.237, 0.67, (1.82115, 24.1)),
        (5.665, 1.42, None),
        (11.711, 1.95, (1.744, 44.8)),
        (-7.564, 0.55, (1.94595, 18)),
        (-14.906, 4.48, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9239450B2/example-4")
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
