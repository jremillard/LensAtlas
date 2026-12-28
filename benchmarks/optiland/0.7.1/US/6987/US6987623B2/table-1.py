"""US6987623B2/table-1: zoom lens, 7 elements, 16.212 to 10.962 mm, f/3.57 to 3.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d8, d13
    1: (16.212, 3.57, 89.0, 2.0, 51.188665),
    2: (13.121, 3.54, 89.0, 7.011, 43.541958),
    3: (10.962, 3.55, 89.0, 12.188, 38.200383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.1259e-05, 7.1821e-17, 9.5022e-22, 1.1088e-26),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (71.0, 1.5, (1.804, 46.58)),  # 1
        (15.7944, 11.7234, None),
        (868.2237, 1.5, (1.804, 46.58)),
        (42.0729, 26.9915, None),
        (22.9118, 6.0, (1.5927, 35.3)),  # 5
        (-33.3466, 6.7773, (1.7725, 49.61)),
        (28.7036, 2.0288, None),
        (INF, d8, None),  # 8: stop
        (26.0111, 9.9565, (1.497, 81.61)),
        (-60.0591, 8.5864, None),  # 10
        (44.5158, 11.0, (1.497, 81.61)),
        (-17.6786, 1.5, (1.84666, 23.78)),
        (-37.3462, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US6987623B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
