"""US8514497B2/example-5: zoom lens, 6 elements, 4.6 to 17.76 mm, f/2.78 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (4.6, 2.78, 40.08, 11.97, 4.07, 2.91, 0.889877),
    2: (11.12, 4.33, 19.22, 2.9, 11.35, 2.75, 0.885175),
    3: (17.76, 5.93, 12.31, 0.5, 18.62, 2.6, 0.873097),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.910365, 4.34254e-04, 8.20182e-08, 2.62593e-07, -5.29966e-09),
    5: (-0.805088, 8.32607e-04, 4.19416e-05, -4.53459e-06, 5.54859e-07),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (58.908, 1.05, (1.98055, 32.3)),  # 1: stop
        (5.296, 1.49, None),
        (8.103, 1.47, (2.1625, 15.2)),
        (13.535, d4, None),
        (4.081, 1.99, (1.864, 40.6)),  # 5
        (-387.078, 0.5, (1.84666, 23.8)),
        (3.363, 0.63, None),
        (9.034, 0.94, (1.7725, 49.6)),
        (-22.918, d9, None),
        (22.853, 1.5, (1.64, 60.1)),  # 10
        (-31.667, d11, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-5")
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
