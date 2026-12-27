"""US8873155B2/example-6: zoom lens, 13 elements, 4.62 to 46.2 mm, f/1.85 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d24
    1: (4.62, 1.85, 38.85, 1.03, 14.98, 1.65, 2.46, 5.75),
    2: (14.88, 2.47, None, 9.39, 3.59, 3.03, 4.52, 10.48),
    3: (46.2, 3.3, None, 18.46, 0.8, 5.82, 11.91, 4.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.83813, 2.11053e-04, -6.5188e-07, -2.08564e-07, 5.60738e-09, -2.15153e-11),
    15: (2.9858, -1.50771e-04, -6.94081e-06, 9.59172e-07, -2.42917e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (31.941, 0.7, (1.84666, 23.9)),  # 1
        (21.494, 3.0, (1.497, 81.5)),
        (389.497, 0.13, None),
        (25.287, 2.0, (1.6968, 55.5)),
        (105.488, d5, None),  # 5
        (-160.176, 0.4, (1.91082, 35.3)),
        (6.231, 2.61, None),
        (-12.525, 0.4, (1.804, 46.6)),
        (38.481, 0.36, None),
        (22.729, 1.35, (1.95906, 17.5)),  # 10
        (-37.936, d11, None),
        (9.983, 1.81, (1.80139, 45.5)),
        (-315.23, 0.92, None),
        (INF, 0.95, None),  # 14: stop
        (18.601, 1.28, (1.437, 95.1)),  # 15
        (966.804, 0.5, (1.84666, 23.9)),
        (8.748, 0.32, None),
        (14.589, 2.15, (1.59522, 67.7)),
        (-9.676, d19, None),
        (-8.119, 0.4, (1.59522, 67.7)),  # 20
        (-20.29, d21, None),
        (25.112, 2.1, (1.788, 47.4)),
        (-15.972, 0.5, (1.92286, 18.9)),
        (-27.452, d24, None),
        (INF, 0.8, (1.51633, 64.1)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873155B2/example-6")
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
