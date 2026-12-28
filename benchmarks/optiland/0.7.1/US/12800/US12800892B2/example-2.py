"""US12800892B2/example-2: zoom lens, 16 elements, 16.48 to 27.08 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d9, d11, d27
    1: (16.48, 2.9, 47.52, 25.15, 3.9, 2.49),
    2: (23.24, 2.9, 39.27, 13.5, 2.69, 10.26),
    3: (27.08, 2.9, 37.53, 8.5, 2.66, 14.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -9.89514e-06, 5.32321e-08, -1.00711e-09, 7.77335e-12, -3.77833e-14, 9.76335e-17, -1.12886e-19),
    26: (0.0, -3.77487e-05, 4.15778e-08, -2.33823e-09, 4.73379e-12, 3.1676e-14, 0.0, 0.0),
    27: (0.0, 5.5154e-06, 9.32432e-09, -6.53949e-10, 1.29016e-12, 1.57567e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d11, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (61.904, 1.4, (1.95375, 32.3)),  # 1
        (20.247, 0.05, (1.5164, 52.2)),
        (18.373, 5.67, None),
        (44.033, 1.2, (1.71828, 55.3)),
        (25.653, 6.21, None),  # 5
        (-106.598, 1.0, (1.497, 81.7)),
        (32.583, 0.15, None),
        (29.498, 5.11, (2.02677, 28.4)),
        (288.201, d9, None),
        (-18.019, 1.2, (1.51588, 64.6)),  # 10
        (-30.092, d11, None),
        (INF, 1.8, None),  # 12: stop
        (117.663, 5.12, (1.497, 81.7)),
        (-23.189, 0.15, None),
        (36.389, 7.48, (1.53775, 74.7)),  # 15
        (-18.38, 1.3, (1.91082, 35.2)),
        (-66.282, 4.31, None),
        (-61.062, 2.4, (1.84666, 23.9)),
        (-25.843, 1.0, (1.6134, 44.3)),
        (110.697, 4.38, None),  # 20
        (42.465, 6.11, (1.497, 81.7)),
        (-27.481, 0.15, None),
        (23.479, 7.82, (1.53775, 74.7)),
        (-24.794, 1.0, (1.83481, 42.7)),
        (21.148, 4.28, None),  # 25
        (-55.112, 1.7, (1.58313, 59.4)),
        (-378.334, d27, None),
        (-762.923, 8.13, (1.48749, 70.2)),
        (-30.263, 10.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12800892B2/example-2")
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
