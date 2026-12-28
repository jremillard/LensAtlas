"""US7830613B2/example-5: zoom lens, 9 elements, 5.06 to 34.09 mm, f/3.14 to 6.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (5.06, 3.14, 40.755, 0.25, 11.22, 5.53, 1.96),
    2: (12.86, 4.03, None, 6.34, 3.94, 6.01, 5.69),
    3: (34.09, 6.04, None, 11.7, 0.7, 16.9, 4.59),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (7.548, -7.20453e-04, 4.6025e-06, 0.0),
    7: (-19.224, -3.45511e-04, -1.38155e-05, 0.0),
    11: (-0.986, 7.82686e-04, -9.1623e-05, 0.0),
    12: (-4.094, 1.33854e-04, -1.75238e-04, 1.11412e-05),
    14: (-0.696, 2.85239e-03, 2.68798e-04, 0.0),
    15: (0.0, 4.2297e-05, -4.51175e-06, 0.0),
    17: (0.0, -5.7322e-04, 2.6052e-05, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (17.912, 0.8, (1.84666, 23.78)),  # 1
        (12.037, 2.98, (1.7725, 49.6)),
        (85.075, d3, None),
        (52.269, 0.75, (1.883, 40.76)),
        (4.5, 2.41, None),  # 5
        (-30.82, 0.6, (1.58313, 59.38)),
        (14.57, 0.1, None),
        (10.821, 1.24, (1.94595, 17.98)),
        (42.997, d9, None),
        (INF, -0.3, None),  # 10: stop
        (4.174, 1.89, (1.497, 81.61)),
        (-12.814, 0.1, None),
        (6.462, 1.35, (2.10225, 16.8)),
        (3.994, d14, None),
        (15.0, 1.48, (1.52542, 55.78)),  # 15
        (-60.061, d16, None),
        (-15.0, 0.8, (1.52542, 55.78)),
        (-14.474, 0.1, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830613B2/example-5")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
