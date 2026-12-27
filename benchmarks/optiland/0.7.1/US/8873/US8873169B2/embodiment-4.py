"""US8873169B2/embodiment-4: zoom lens, 9 elements, 5.12 to 49 mm, f/3.33 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d16, d18
    1: (5.12, 3.33, 37.81, 1.33, 14.21, 1.0, 1.0, 6.57),
    2: (17.75, 4.69, None, 12.11, 3.07, 4.15, 1.52, 9.97),
    3: (49.0, 6.08, None, 22.48, 0.45, 6.03, 11.19, 4.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1615.61, -7.25163e-06, 1.37358e-07, -1.19462e-09, 5.11325e-12),
    4: (-15.6497, -1.85047e-04, 1.26819e-05, -4.33901e-07, 6.21283e-09),
    5: (-0.862527, -9.93858e-05, 2.71283e-05, -1.68074e-06, 4.40656e-08),
    8: (-1.29443, 1.30136e-04, 2.48392e-05, 2.20976e-06, -3.98877e-07),
    9: (-297.32, -2.7774e-04, 7.79317e-05, -3.65264e-06, -9.96629e-08),
    17: (-0.343047, -1.69549e-05, 3.54151e-06, -1.49724e-07, 2.8678e-09),
}  # fmt: skip


def rows(d3, d7, d14, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (21.306, 0.8, (2.10205, 16.8)),  # 1
        (18.439, 3.1, (1.55332, 71.7)),
        (-238.729, d3, None),
        (-18.558, 0.7, (1.85135, 40.1)),
        (5.112, 2.5, None),  # 5
        (11.913, 1.0, (2.10205, 16.8)),
        (25.397, d7, None),
        (6.722, 1.2, (1.58313, 59.4)),
        (-41.301, 0.92, None),
        (INF, 1.48, None),  # 10: stop
        (11.609, 0.5, (1.92286, 18.9)),
        (6.246, 0.46, None),
        (87.268, 1.2, (1.60311, 60.6)),
        (-9.505, d14, None),
        (-44.923, 0.5, (1.883, 40.8)),  # 15
        (41.16, d16, None),
        (11.788, 1.9, (1.55332, 71.7)),
        (-400.833, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.9, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873169B2/embodiment-4")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
