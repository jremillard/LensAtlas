"""US8325424B2/table-17: zoom lens, 8 elements, 5.147 to 29.09 mm, f/3.28 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1467, 3.2798, 39.6446, 0.5, 13.7902, 2.0482, 5.6833, 0.516459),
    2: (12.2494, 4.14117, None, 6.789, 4.9612, 6.1467, 6.268, 0.485542),
    3: (29.0902, 5.61334, None, 14.0599, 1.45, 13.9872, 2.5617, 0.486676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.49664e-06, 8.32166e-08, -1.86812e-09, 1.35563e-11),
    4: (0.0, 3.21225e-04, -3.69715e-06, 1.31982e-08, 7.4933e-11),
    5: (-3.85293, 2.46791e-03, -5.22942e-05, 1.46924e-06, -2.07319e-08),
    9: (-0.341482, -2.06492e-04, -4.06797e-06, 1.45582e-06, 2.49143e-07),
    14: (0.0, -1.53654e-04, 2.28406e-05, -1.1975e-06, 2.33325e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (29.91925, 0.7, (2.0017, 20.6)),  # 1
        (19.98281, 2.8, (1.76802, 49.2)),
        (-103.2502, d3, None),
        (-22.49507, 0.9, (1.85976, 40.6)),
        (5.57366, 0.9055, None),  # 5
        (7.37692, 1.7, (1.94595, 18)),
        (16.02009, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.61199, 2.0, (1.85976, 40.6)),
        (-24.8835, 0.75, (1.84666, 23.8)),  # 10
        (4.014, 0.65, None),
        (37.05789, 1.7, (1.883, 40.8)),
        (-13.32109, d13, None),
        (-53.65745, 1.75, (1.72916, 54.7)),
        (-10.88388, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-17")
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
