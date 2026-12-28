"""US12372764B2/example-3: zoom lens, 13 elements, 70 to 300 mm, f/4.2 to 7.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d17, d20, d23
    1: (70.0, 4.2, 17.17, 4.56, 41.56, 19.67, 1.0, 38.95, 23.56),
    2: (149.64, 6.04, 8.23, 34.02, 24.34, 11.78, 4.23, 21.92, 62.47),
    3: (300.0, 7.2, 4.12, 66.82, 5.16, 3.01, 7.82, 3.52, 105.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -6.21812e-05, -6.99576e-08, -9.13103e-11, -2.47166e-12, 1.49716e-14),
    17: (0.0, -4.63866e-05, -2.29469e-08, -7.19123e-11, -7.36741e-13, 5.69474e-15),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (72.901, 5.0, (1.48749, 70.2)),  # 1
        (-5116.308, 0.15, None),
        (96.485, 1.9, (1.8061, 40.7)),
        (38.718, 5.96, (1.5941, 60.5)),
        (151.108, d5, None),  # 5
        (-138.145, 1.0, (1.755, 52.3)),
        (25.532, 2.85, (2.0509, 26.9)),
        (44.316, d8, None),
        (INF, 0.6, None),  # 9: stop
        (40.918, 3.54, (1.5941, 60.5)),  # 10
        (-110.268, 5.49, None),
        (-40.305, 1.3, (2.00069, 25.5)),
        (-86.998, d13, None),
        (-32.977, 2.71, (1.5941, 60.5)),
        (-19.917, 0.36, None),  # 15
        (-28.313, 2.5, (1.6804, 18.1)),
        (-28.575, d17, None),
        (43.49, 1.0, (1.84666, 73.8)),
        (34.968, 2.47, (1.497, 81.5)),
        (73.461, d20, None),  # 20
        (1108.89, 3.1, (1.92119, 24)),
        (-60.469, 0.95, (1.83481, 42.7)),
        (47.468, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12372764B2/example-3")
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
