"""US8004772B2/table-65: zoom lens, 7 elements, 4.715 to 22.479 mm, f/2.83 to 6.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.7145, 2.82795, 39.1095, 11.44, 0.8955, 4.8353, 1.039315),
    2: (10.4216, 4.62162, None, 3.4367, 8.6718, 4.4019, 1.005782),
    3: (22.4791, 6.42143, None, 0.15, 24.7468, 1.6804, 0.972752),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.62205e-04, -5.63958e-06, 3.53569e-08, 0.0),
    2: (-1.52605, 1.70369e-03, 2.17529e-05, -5.40577e-07, 8.14121e-09),
    5: (-0.435512, -8.4445e-07, 3.99899e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (34.182, 1.35, (1.883, 40.8)),  # 1
        (4.699, 1.887, None),
        (7.07, 1.6, (1.92287, 18.9)),
        (10.878, d4, None),
        (4.251, 2.0, (1.7725, 49.6)),  # 5
        (8.928, 0.5, (1.64769, 33.8)),
        (3.698, 0.48, None),
        (8.665, 0.5, (1.76183, 26.5)),
        (4.04, 2.0, (1.60311, 60.6)),
        (-12.326, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (26.454, 1.6, (1.60311, 60.6)),
        (-48.996, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-65")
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
