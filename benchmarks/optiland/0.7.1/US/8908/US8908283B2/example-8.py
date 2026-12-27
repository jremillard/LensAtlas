"""US8908283B2/example-8: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d21
    1: (18.5, 3.7, 39.0, 32.95, 2.5, 16.46, 38.341239),
    2: (35.2, 5.0, None, 10.3, 7.85, 11.1, 54.452898),
    3: (53.4, 5.9, None, 2.83, 12.08, 6.87, 72.53535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4776e-05, 7.6999e-08, -1.4364e-10, 9.056e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (123.1562, 1.9, (1.5168, 64.1)),  # 1
        (15.5, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-183.9004, 1.5, (1.62299, 58.2)),
        (53.4327, 1.1, None),  # 5
        (29.8607, 3.1, (2.0017, 20.7)),
        (44.5512, d7, None),
        (34.0508, 0.9, (1.84666, 23.8)),
        (18.0131, 4.2, (1.51823, 58.9)),
        (-30.6255, 0.1, None),  # 10
        (19.8978, 1.9, (1.51823, 58.9)),
        (40.4509, d12, None),
        (INF, 2.9, None),  # 13: stop
        (-36.2369, 2.75, (1.85026, 32.4)),
        (-10.7239, 0.8, (1.804, 46.6)),  # 15
        (96.3187, d16, None),
        (INF, 3.2, (1.51823, 58.9)),
        (-24.2955, 0.1, None),
        (138.8999, 5.2, (1.48749, 70.5)),
        (-16.5664, 1.3, (1.85026, 32.4)),  # 20
        (-42.2488, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908283B2/example-8")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
