"""US8134783B2/embodiment-2: zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.62, 1.85, 28.89, 0.55, 22.22, 5.64, 6.64),
    2: (9.89, 2.2, 11.43, 10.63, 12.13, 3.07, 9.22),
    3: (72.39, 3.5, 1.58, 20.72, 2.05, 9.43, 2.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.541383, -1.52169e-05, -1.89205e-07, 9.8985e-09),
    14: (-32.1918, 2.03935e-04, -2.22126e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (44.369, 1.2, (1.8466, 23.4)),  # 1
        (22.958, 4.69, (1.60311, 60.6)),
        (-264.248, 0.2, None),
        (20.207, 2.71, (1.6968, 55.5)),
        (51.401, d5, None),  # 5
        (27.518, 0.8, (1.883, 40.8)),
        (6.535, 2.28, None),
        (-17.635, 0.6, (1.804, 46.6)),
        (7.145, 0.86, None),
        (9.172, 1.5, (1.92286, 18.9)),  # 10
        (39.382, d11, None),
        (INF, 1.56, None),  # 12: stop
        (6.897, 3.03, (1.58313, 59.4)),
        (-43.01, 0.15, None),
        (10.827, 0.7, (1.84666, 23.8)),  # 15
        (6.232, d16, None),
        (12.586, 2.96, (1.48749, 70.2)),
        (-5.717, 0.6, (1.8061, 33.3)),
        (-9.733, d19, None),
        (INF, 2.0, (1.51633, 64.1)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8134783B2/embodiment-2")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
