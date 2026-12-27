"""US8437090B2/example-3: zoom lens, 11 elements, 4.4 to 50.75 mm, f/3.58 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (4.4, 3.58, 43.44, 0.7, 17.29, 1.0, 1.09, 7.21),
    2: (14.86, 5.03, None, 12.08, 4.88, 2.36, 2.13, 12.07),
    3: (50.75, 6.09, None, 27.83, 1.02, 4.21, 9.62, 8.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.10287, 6.93044e-04, 1.62873e-05, -3.39845e-07, 1.85149e-08),
    12: (-1.40191, 6.64943e-05, 3.39935e-06, 3.8562e-07, 2.94359e-08),
    13: (-123.906, -4.48665e-05, 1.2454e-05, 6.51078e-08, 4.76659e-08),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (41.718, 1.0, (1.84666, 23.9)),  # 1
        (28.35, 3.0, (1.497, 81.5)),
        (270.615, 0.1, None),
        (37.07, 2.0, (1.6968, 55.5)),
        (198.718, d5, None),  # 5
        (-19399.678, 1.03, (1.85135, 40.1)),
        (5.891, 2.84, None),
        (-35.292, 0.6, (1.804, 46.6)),
        (19.252, 0.2, None),
        (10.873, 1.4, (1.94595, 18)),  # 10
        (38.1, d11, None),
        (7.535, 1.4, (1.58313, 59.4)),
        (-39.703, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (16.098, 0.6, (1.94595, 18)),  # 15
        (7.574, 0.29, None),
        (29.633, 1.45, (1.60311, 60.6)),
        (-9.543, d18, None),
        (-25.546, 0.5, (1.48749, 70.2)),
        (21.446, d20, None),  # 20
        (13.911, 1.6, (1.6968, 55.5)),
        (63.769, d22, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8437090B2/example-3")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
