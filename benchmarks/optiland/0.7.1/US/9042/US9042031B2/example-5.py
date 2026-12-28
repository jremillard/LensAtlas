"""US9042031B2/example-5: zoom lens, 13 elements, 4.42 to 67.77 mm, f/3.16 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (4.42, 3.16, 37.02, 0.51, 11.57, 13.3, 0.78, 7.6, 6.92, 0.519971),
    2: (29.69, 5.15, 7.44, 19.24, 2.01, 3.65, 10.44, 11.12, 3.4, 0.532201),
    3: (67.77, 5.85, 3.27, 25.51, 0.95, 0.35, 13.73, 11.61, 2.91, 0.591838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0767669, -1.04295e-04, -1.9157e-06, 1.31689e-09, -1.22263e-09),
    16: (0.197782, -7.19392e-05, 7.10755e-08, -1.48419e-08, 0.0),
    17: (-136.483, 9.64577e-05, 0.0, 0.0, 0.0),
    26: (0.0, -6.87779e-06, 9.74986e-07, -3.24927e-08, 4.1593e-10),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (38.533, 1.1, (1.84666, 23.8)),  # 1
        (23.129, 3.3, (1.48749, 70.2)),
        (108.394, 0.1, None),
        (30.124, 2.4, (1.7725, 49.6)),
        (176.189, d5, None),  # 5
        (151.976, 1.05, (1.85135, 40.1)),
        (6.659, 3.84, None),
        (-14.597, 0.65, (1.883, 40.8)),
        (21.93, 0.2, None),
        (17.534, 2.0, (1.94595, 18)),  # 10
        (-35.574, d11, None),
        (INF, 7.15, (1.834, 37.2)),
        (INF, 0.48, None),
        (-30.246, 0.6, (1.883, 40.8)),
        (-56.67, d15, None),  # 15
        (8.78, 2.15, (1.55332, 71.7)),
        (-121.803, 1.02, None),
        (INF, 1.02, None),  # 18: stop
        (11.059, 0.61, (1.84666, 23.8)),
        (8.171, 1.3, None),  # 20
        (13.168, 3.55, (1.48749, 70.2)),
        (-6.016, 0.6, (1.883, 40.8)),
        (-11.95, d23, None),
        (-130.666, 0.7, (1.48749, 70.2)),
        (8.359, d25, None),  # 25
        (12.331, 3.5, (1.48749, 70.2)),
        (-24.656, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.6, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9042031B2/example-5")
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
