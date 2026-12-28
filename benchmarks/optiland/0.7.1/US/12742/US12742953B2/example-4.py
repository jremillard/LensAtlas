"""US12742953B2/example-4: zoom lens, 16 elements, 203 to 776 mm, f/6.43 to 9.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d8, d17, d20, d24, d27
    1: (203.0, 6.43, 6.08, 27.42, 45.45, 59.88, 25.74, 28.13, 37.0),
    2: (389.29, 6.96, 3.18, 103.19, 39.63, 58.99, 13.62, 29.92, 54.05),
    3: (776.0, 9.18, 1.6, 133.06, 4.42, 60.55, 3.0, 30.55, 97.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 2.4535e-07, -4.04728e-11, 1.59426e-14),
}  # fmt: skip


def rows(d5, d8, d17, d20, d24, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (186.469, 9.88, (1.48749, 70.2)),  # 1
        (-726.912, 39.2, None),
        (177.233, 10.76, (1.497, 81.5)),
        (-193.647, 2.7, (1.6134, 44.3)),
        (242.431, d5, None),  # 5
        (-142.676, 2.27, (1.84666, 23.8)),
        (-63.835, 0.8, (1.7725, 49.6)),
        (109.425, d8, None),
        (61.333, 7.63, (1.497, 81.5)),
        (-92.115, 0.55, None),  # 10
        (1476.984, 1.35, (1.7725, 49.6)),
        (34.399, 5.97, (1.54072, 47.2)),
        (-351.449, 0.45, None),
        (108.611, 5.56, (1.51823, 58.9)),
        (-45.439, 1.3, (1.7725, 49.6)),  # 15
        (-921.975, 6.06, None),
        (INF, d17, None),  # 17: stop
        (68.543, 1.3, (2.00069, 25.5)),
        (34.997, 4.2, (1.6134, 44.3)),
        (-76.767, d20, None),  # 20
        (-37.068, 1.34, (1.51742, 52.4)),
        (-35.632, 0.15, None),
        (117.721, 0.9, (1.59522, 67.7)),
        (29.286, d24, None),
        (-43.555, 1.3, (1.497, 81.5)),  # 25
        (43.555, 5.02, (1.72047, 34.7)),
        (-318.157, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12742953B2/example-4")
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
