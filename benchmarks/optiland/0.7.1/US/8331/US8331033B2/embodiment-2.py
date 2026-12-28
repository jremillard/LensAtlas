"""US8331033B2/embodiment-2: zoom lens, 6 elements, 3.754 to 10.699 mm, f/3.2 to 5.2. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d11
    1: (3.754, 3.2, 41.23235, 2.6584, 4.35777, 1.38855),
    2: (6.0422, 4.4451, 25.3022, 0.72395, 4.06276, 3.61801),
    3: (10.699, 5.2, 14.73385, 0.75945, 0.9075, 6.73777),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.0, -3.505e-04, -2.9877e-05, 1.2697e-06),
    2: (-2.2356, 2.3132e-03, -1.3396e-04, 3.2976e-06),
    3: (-5.0, 3.9494e-03, -7.5246e-04, 1.2324e-04),
    4: (-5.0, -6.9865e-04, -3.5969e-04, 1.3333e-04),
    6: (-0.9253, 7.7157e-03, 1.4966e-03, 3.696e-04),
    7: (-3.833, 3.2496e-02, -7.6552e-03, 3.3221e-04),
    8: (5.0, 5.2474e-02, -1.464e-02, -1.7927e-03),
    9: (-1.1017, 5.8179e-02, 1.0094e-02, -3.1682e-03),
    10: (-1.1413, -2.8077e-03, 7.8721e-03, -7.6138e-04),
    11: (-3.0502, 2.4355e-02, -1.0338e-02, 2.0293e-03),
    12: (-5.0, -3.0138e-03, 8.8735e-04, -2.0557e-05),
    13: (2.9075, -2.3112e-03, 6.1173e-04, 3.0823e-05),
}  # fmt: skip


def rows(d2, d4, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-55.6233, 0.55, (1.7432, 49.34)),  # 1
        (4.3538, d2, None),
        (4.7889, 0.8271, (1.63493, 23.89)),
        (10.0506, d4, None),
        (INF, 0.0, None),  # 5: stop
        (2.1627, 1.2014, (1.53071, 55.67)),
        (-4.5237, 0.2, None),
        (-22.7535, 0.5, (1.63493, 23.89)),
        (2.6428, 0.2018, None),
        (2.2752, 0.8843, (1.53071, 55.67)),  # 10
        (1.8986, d11, None),
        (43.0787, 1.5853, (1.63493, 23.89)),
        (-8.6832, 0.8454, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8331033B2/embodiment-2")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
