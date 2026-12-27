"""US8270090B2/example-1: zoom lens, 12 elements, 5.07 to 17.8 mm, f/3.56 to 5.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.07, 3.56, 40.455, 0.5, 11.94, 5.37, 1.51),
    2: (9.4, 4.52, None, 7.19, 5.25, 3.89, 2.99),
    3: (17.8, 5.02, None, 11.94, 0.5, 2.05, 4.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.55943e-05, -8.82117e-07, 7.92269e-09, -8.91766e-11),
    6: (0.0, -1.11159e-04, 3.27232e-09, 0.0, 0.0),
    7: (0.0, -3.42615e-05, -7.16361e-07, 9.1725e-09, -6.93053e-11),
    13: (0.0, -2.18121e-04, -5.57157e-05, 8.11255e-06, -3.75677e-07),
    14: (0.0, 4.45866e-07, -5.4727e-05, 9.16207e-06, -4.54345e-07),
    16: (0.0, -4.68757e-04, -3.89983e-05, 6.28092e-06, -3.862e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.019, 0.8, (2.00069, 25.46)),  # 1
        (9.776, 2.0, None),
        (INF, 8.2, (2.00069, 25.46)),
        (INF, 0.3, None),
        (15.93, 2.83, (1.76802, 49.24)),  # 5
        (-20.949, 0.5, (1.92286, 20.88)),
        (-21.297, d7, None),
        (49.723, 0.5, (1.883, 40.76)),
        (7.369, 1.21, None),
        (-18.724, 0.45, (1.883, 40.76)),  # 10
        (8.949, 1.03, (1.92286, 20.88)),
        (5779.908, d12, None),
        (7.575, 1.55, (1.61881, 63.85)),
        (-748.191, 1.0, None),
        (INF, d15, None),  # 15: stop
        (7.389, 2.21, (1.62299, 58.12)),
        (-8.667, 0.54, (1.92286, 20.88)),
        (-15.24, d18, None),
        (-15.019, 0.5, (2.0033, 28.27)),
        (4.385, 2.76, (1.497, 81.54)),  # 20
        (23.375, 0.95, None),
        (16.401, 1.86, (1.84666, 23.78)),
        (-170.129, 2.97, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8270090B2/example-1")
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
