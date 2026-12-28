"""US8854504B2/example-4: zoom lens, 8 elements, 18.54 to 53.95 mm, f/3.43 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d14, d16
    1: (18.54, 3.43, 36.38, 24.58, 6.09, 6.54, 11.66, 19.47),
    2: (30.48, 4.2, 24.14, 10.34, 4.81, 9.93, 8.39, 30.15),
    3: (53.95, 5.88, 14.21, 1.48, 5.46, 13.65, 3.39, 51.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -6.63507e-06, -2.20287e-09, 1.82425e-11, 0.0),
    16: (0.0, 4.35145e-05, 2.51847e-08, -1.96248e-10, 2.18559e-12),
}  # fmt: skip


def rows(d6, d8, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (35.139, 1.3, (1.7859, 44.2)),  # 1
        (14.063, 6.84, None),
        (-48.686, 1.1, (1.7725, 49.6)),
        (69.198, 0.25, None),
        (28.658, 2.0, (1.94595, 18)),  # 5
        (65.207, d6, None),
        (25.516, 2.0, (1.58913, 61.2)),
        (-575.299, d8, None),
        (INF, 0.6, None),  # 9: stop
        (22.775, 0.8, (1.902, 25.1)),  # 10
        (11.776, 3.78, (1.6779, 55.3)),
        (-254.428, d12, None),
        (-224.057, 1.2, (1.497, 81.5)),
        (27.761, d14, None),
        (17.315, 2.63, (1.6935, 53.2)),  # 15
        (27.006, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8854504B2/example-4")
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
