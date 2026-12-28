"""US8208205B2/embodiment-8: zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.39 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.68, 3.39, 30.11, 13.78, 11.11, 0.993651),
    2: (12.81, 4.57, 16.83, 4.33, 16.1, 1.019547),
    3: (18.94, 5.76, 11.56, 1.0, 21.1, 1.039212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.330479, -2.45765e-04, 8.37793e-06, -6.65542e-07, 1.51995e-08),
    5: (0.0, -5.6144e-04, -1.79268e-05, -4.34827e-06, 8.95422e-08),
    6: (0.0, -7.6784e-04, 7.64241e-06, 0.0, 0.0),
    10: (0.0, 2.40221e-03, 8.80635e-05, 3.31171e-06, 1.42656e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-25.066, 1.0, (1.864, 40.6)),  # 1
        (7.264, 1.73, None),
        (13.362, 1.5, (1.84666, 23.8)),
        (246.836, d4, None),
        (5.017, 2.0, (1.59201, 67)),  # 5: stop
        (-9.559, 0.23, None),
        (-5.388, 1.05, (1.66672, 48.3)),
        (-5.677, 0.1, None),
        (87.144, 0.5, (1.7552, 27.5)),
        (7.543, d10, None),  # 10
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-8")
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
