"""US8873155B2/example-5: zoom lens, 12 elements, 4.21 to 61.62 mm, f/1.7 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23
    1: (4.21, 1.7, 29.08, 0.65, 19.88, 6.96, 6.07),
    2: (16.22, 2.6, None, 13.24, 7.29, 2.67, 10.36),
    3: (61.62, 2.8, None, 19.73, 0.8, 8.76, 4.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.169407, -1.34721e-05, -3.98984e-06, -6.77875e-09),
    15: (0.0487468, -3.00764e-04, 5.41178e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (38.028, 1.0, (1.84666, 23.9)),  # 1
        (21.29, 4.0, (1.60311, 60.6)),
        (-37187.686, 0.2, None),
        (19.811, 2.6, (1.6968, 55.5)),
        (51.812, d5, None),  # 5
        (32.23, 0.6, (1.883, 40.8)),
        (4.759, 2.35, None),
        (-24.051, 0.5, (1.7725, 49.6)),
        (18.543, 0.34, None),
        (9.377, 1.2, (1.95906, 17.5)),  # 10
        (21.129, d11, None),
        (INF, 0.7, None),  # 12: stop
        (18.373, 1.6, (1.7433, 49.3)),
        (-342.165, 0.52, None),
        (11.071, 2.0, (1.4971, 81.6)),  # 15
        (-26.997, 0.12, None),
        (18.211, 0.5, (1.84666, 23.9)),
        (8.561, 2.01, None),
        (-10.177, 1.2, (1.48749, 70.2)),
        (-8.592, d20, None),  # 20
        (19.233, 1.8, (1.804, 46.6)),
        (-19.436, 0.55, (1.95906, 17.5)),
        (-49.56, d23, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, 0.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873155B2/example-5")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
