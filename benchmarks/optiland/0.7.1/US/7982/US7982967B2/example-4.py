"""US7982967B2/example-4: zoom lens, 12 elements, 4.41 to 17.98 mm, f/2.87 to 3.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23, d25, d27
    1: (4.41, 2.87, 39.38, 0.7, 28.88, 8.13, 1.51, 3.35, 8.34, 1.005891),
    2: (8.1, 3.36, 25.57, 6.29, 14.44, 5.35, 2.4, 3.95, 12.34, 0.998492),
    3: (125.6, 5.91, 1.77, 55.29, 1.47, 1.47, 13.82, 13.75, 9.67, 1.012021),
    4: (4.91, 2.95, 38.25, -0.85, 24.29, 6.85, 1.7, 2.69, 9.55, 1.005763),
    5: (17.98, 3.91, 12.16, 27.8, 6.35, 6.54, 3.53, 7.91, 14.91, 1.011834),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.590255, -5.37746e-05, -5.67193e-07, 1.40988e-08),
    16: (-10.3304, -1.48888e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (92.663, 1.7, (1.8061, 33.3)),  # 1
        (44.307, 5.3, (1.497, 81.5)),
        (-613.98, 0.2, None),
        (45.199, 4.0, (1.60311, 60.6)),
        (211.633, d5, None),  # 5
        (38.681, 1.0, (1.883, 40.8)),
        (9.6, 2.8, None),
        (31.721, 0.8, (1.883, 40.8)),
        (9.518, 3.2, None),
        (-34.586, 0.7, (1.883, 40.8)),  # 10
        (434.24, 0.2, None),
        (18.107, 2.0, (1.94595, 18)),
        (122.065, d13, None),
        (INF, d14, None),  # 14: stop
        (10.468, 3.0, (1.58313, 59.4)),  # 15
        (-38.643, 3.95, None),
        (39.846, 0.7, (1.84666, 23.9)),
        (9.348, 0.6, None),
        (18.711, 2.0, (1.48749, 70.2)),
        (-21.472, 0.3, None),  # 20
        (INF, d21, None),
        (-13.247, 1.0, (1.48749, 70.2)),
        (-22.6, d23, None),
        (26.314, 2.0, (1.48749, 70.2)),
        (-26.032, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7982967B2/example-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
