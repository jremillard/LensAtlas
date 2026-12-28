"""US12174356B2/table-1: zoom lens, 7 elements, 15.46 to 43.65 mm, f/4.16 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d15
    1: (15.46, 4.16, 38.73, 36.48, 1.54, 8.25, 26.19),
    2: (24.0, 4.92, 29.65, 17.48, 1.6, 8.19, 34.03),
    3: (43.65, 6.5, 17.38, 0.92, 2.61, 7.18, 49.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -6.16999e-05, 9.64091e-08, -6.24666e-10, 1.15838e-11, 5.52161e-14),
    4: (0.0, -7.5802e-05, -6.07857e-10, 1.24373e-09, -5.09126e-12, -7.700126e-15),
    14: (0.0, -8.02055e-05, -6.36693e-07, -8.04272e-10, -6.04362e-11, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (81.305, 1.15, (1.63854, 55.4)),  # 1
        (14.228, 8.51, None),
        (-1000.0, 2.0, (1.5311, 55.9)),
        (54.155, 0.7, None),
        (201.759, 2.26, (1.84666, 23.8)),  # 5
        (-109.647, d6, None),
        (154.918, 1.8, (1.51742, 52.4)),
        (-41.663, 1.69, None),
        (INF, 1.0, None),  # 9: stop
        (13.449, 3.04, (1.59522, 67.7)),  # 10
        (519.4, d11, None),
        (-462.121, 0.6, (1.84666, 23.8)),
        (29.053, d13, None),
        (-144.347, 1.64, (1.58313, 59.4)),
        (-64.118, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12174356B2/table-1")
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
