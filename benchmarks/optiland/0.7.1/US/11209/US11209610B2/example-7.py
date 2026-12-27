"""US11209610B2/example-7: zoom lens, 20 elements, 99.69 to 209.36 mm, f/5.77 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (99.69, 5.77, 14.9, 1.25, 21.72, 17.3),
    2: (149.54, 5.77, None, 17.13, 12.48, 10.66),
    3: (209.36, 5.74, None, 25.25, 1.79, 13.23),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    31: (0.0, -7.289139e-06, -5.5172509e-07, 2.2452804e-07, -1.1808333e-08, -8.7637007e-09, 1.2614587e-09, 7.1603755e-11, -2.0219986e-11, 1.5224996e-13, 1.2476266e-13, -3.7116058e-15, -2.8354186e-16, 1.1552206e-17),
    32: (0.0, -4.2750585e-06, 2.2949235e-07, -1.7933828e-07, 5.4603499e-08, -3.9499724e-09, -9.261975e-10, 1.5123134e-10, 8.9856947e-13, -1.2034052e-12, 3.0266582e-14, 3.7062197e-15, -1.1951128e-16, -2.628196e-18),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (97.1517, 1.4999, (1.93279, 34.72)),  # 1
        (57.3057, 6.7131, (1.497, 81.54)),
        (-765.1238, 0.1, None),
        (48.5409, 6.5178, (1.43875, 94.66)),
        (538.4332, d5, None),  # 5
        (140.8064, 4.5295, (1.801, 34.97)),
        (-56.5642, 1.11, (1.58144, 40.75)),
        (24.4658, 6.1079, None),
        (-90.939, 1.1101, (1.48749, 70.24)),
        (29.4669, 3.3999, (1.84666, 23.78)),  # 10
        (138.9307, 4.6001, None),
        (-27.8785, 0.8299, (1.59551, 39.24)),
        (-324.1009, d13, None),
        (580.8065, 2.4499, (1.92286, 18.9)),
        (-57.2403, 0.1926, None),  # 15
        (52.8581, 3.4599, (1.603, 65.44)),
        (-58.4096, 0.7499, (1.95906, 17.47)),
        (145.8288, d18, None),
        (INF, 0.1999, None),  # 19: stop
        (20.4078, 6.0001, (1.497, 81.54)),  # 20
        (-124.9852, 0.15, None),
        (333.4334, 3.0099, (1.48749, 70.24)),
        (-48.2954, 0.62, (1.78475, 51.9)),
        (14.6029, 5.4561, (1.48749, 70.24)),
        (-443.2618, 3.494, None),  # 25
        (92.1986, 4.0, (1.64769, 33.79)),
        (-16.9618, 0.7101, (1.618, 63.33)),
        (41.8629, 2.0001, None),
        (-434.9528, 0.6099, (1.91082, 35.25)),
        (62.4967, 4.0459, None),  # 30
        (42.436, 6.3799, (1.51633, 64.06)),
        (-47.1998, 14.3001, None),
        (-26.2952, 1.0, (1.48749, 70.24)),
        (-49.1553, 48.9234, None),
        (INF, 3.2, (1.5168, 64.2)),  # 35
        (INF, 1.0094, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11209610B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
