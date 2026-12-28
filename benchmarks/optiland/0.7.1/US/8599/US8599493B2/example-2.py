"""US8599493B2/example-2: zoom lens, 14 elements, 3.65 to 42.02 mm, f/1.65 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d27, d29
    1: (3.65, 1.65, 39.45, 0.7, 32.31, 7.81, 7.43, 0.492918),
    2: (18.93, 2.68, 9.0, 23.34, 9.67, 3.64, 11.6, 0.497778),
    3: (42.02, 3.0, 4.08, 30.49, 2.52, 5.24, 10.0, 0.50073),
}

ASPHERES = {  # surface: K, A3, A4, ... A9
    19: (-0.831003, 6.7117e-05, 0.0, 1.09709e-05, 0.0, -3.20256e-08, 0.0, 5.31716e-10),
    20: (0.0, 8.19723e-05, 0.0, 1.95052e-05, 0.0, -3.12293e-07, 0.0, 2.53983e-09),
}  # fmt: skip


def rows(d11, d17, d22, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (77.6, 1.8, (1.84666, 23.9)),  # 1
        (35.908, 9.12, None),
        (-120.693, 3.08, (1.48749, 70.2)),
        (-60.255, 2.51, None),
        (-38.556, 1.7, (1.8061, 33.3)),  # 5
        (-149.767, 4.93, (1.7725, 49.6)),
        (-47.67, 0.2, None),
        (56.584, 6.41, (1.60311, 60.6)),
        (-111.309, 0.15, None),
        (31.613, 4.16, (1.60311, 60.6)),  # 10
        (99.108, d11, None),
        (51.558, 0.7, (1.83481, 42.7)),
        (7.588, 4.56, None),
        (-25.58, 0.6, (1.804, 46.6)),
        (20.458, 0.58, None),  # 15
        (16.326, 2.73, (1.92286, 18.9)),
        (262.277, d17, None),
        (INF, 0.8, None),  # 18: stop
        (9.103, 3.8, (1.58313, 59.4)),
        (-200.45, 2.04, None),  # 20
        (18.423, 0.7, (1.834, 37.2)),
        (8.216, d22, None),
        (13.608, 1.66, (1.60311, 60.6)),
        (-28.507, 0.17, None),
        (21.864, 1.97, (1.60311, 60.6)),  # 25
        (-13.045, 0.6, (1.84666, 23.9)),
        (77.145, d27, None),
        (INF, 4.2, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8599493B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
