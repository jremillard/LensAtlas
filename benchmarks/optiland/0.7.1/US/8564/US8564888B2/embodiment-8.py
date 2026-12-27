"""US8564888B2/embodiment-8: zoom lens, 7 elements, 4.57 to 12.89 mm, f/3.14 to 5.18. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11
    1: (4.57, 3.137, 36.416, 4.231, 0.758, 2.057),
    2: (7.64, 4.383, None, 2.167, 0.721, 4.157),
    3: (12.89, 5.181, None, 0.172, 1.542, 5.332),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0, -3.19351e-03, 2.6342e-04, 1.16363e-05),
    3: (-1.0, -2.77149e-03, 2.14794e-04, 5.18982e-05),
    4: (-1.0, 1.88539e-03, 3.55638e-04, 0.0),
    5: (-1.0, 5.68662e-03, -7.24378e-04, 0.0),
    7: (0.0, 1.78188e-02, -8.88828e-04, 0.0),
    9: (11.588, 2.35797e-02, -1.00377e-04, 1.61425e-04),
    11: (0.0, -1.32598e-03, 2.94203e-04, -3.40185e-04),
    13: (-1.0, 5.47362e-03, -6.78501e-04, 2.75097e-05),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-5.6531, 0.5, (1.58913, 61.14)),  # 1
        (9.8, 0.25, (1.63494, 23.22)),
        (16.8078, d3, None),
        (2.9908, 0.911, (1.85135, 40.1)),
        (-31.7144, 0.1, None),  # 5
        (INF, 0.1518, None),  # 6: stop
        (6.6515, 0.75, (1.76802, 49.24)),
        (-4.5, 0.4, (1.84666, 23.78)),
        (4.8113, d9, None),
        (44.8931, 0.5, (1.81474, 37.03)),  # 10
        (3.8464, d11, None),
        (-32.1035, 1.3, (1.82114, 24.06)),
        (-4.0, 0.4217, None),
        (INF, 0.3796, (1.51633, 64.14)),
        (INF, 0.29, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8564888B2/embodiment-8")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
