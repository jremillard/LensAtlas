"""US8189074B2/embodiment-24: zoom lens, 12 elements, 14.359 to 43.467 mm, f/3.6 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d8, d13, d17, d21
    1: (14.3587, 3.60081, 40.8109, 23.5922, 2.46, 2.8, 10.1976, 14.943431),
    2: (24.4033, 4.70042, None, 9.5594, 3.2254, 8.7329, 7.6335, 19.131368),
    3: (43.467, 5.75085, None, 1.5003, 2.725, 20.5297, 2.0, 25.237675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.27752e-05, 2.49201e-07, 2.40244e-09, 6.33394e-12),
    8: (0.0, 1.49695e-04, 6.31479e-07, 2.46035e-08, -7.51934e-11),
    19: (0.0, 2.04195e-05, 2.02892e-07, -5.02541e-09, 3.22068e-11),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (29.172, 1.1, (1.84337, 40.7)),  # 1
        (13.1338, 5.9577, None),
        (-98.4934, 0.8, (1.8042, 46.5)),
        (23.8129, 0.5433, None),
        (19.946, 2.4726, (1.94595, 18)),  # 5
        (48.0508, d6, None),
        (13.2689, 5.0, (1.78964, 41.9)),
        (16.1309, d8, None),
        (16.6639, 0.7, (1.93637, 19.8)),
        (9.4905, 0.01, (1.56732, 42.8)),  # 10
        (9.4905, 2.6473, (1.72916, 54.7)),
        (-82.7418, 0.712, None),
        (INF, d13, None),  # 13: stop
        (-52.6165, 0.6, (1.80621, 32.4)),
        (12.0322, 0.01, (1.56732, 42.8)),  # 15
        (12.0322, 2.0004, (1.84666, 23.8)),
        (40.336, d17, None),
        (25.9978, 4.1177, (1.70226, 48.7)),
        (-15.8915, 1.6043, None),
        (-13.3578, 0.8, (1.8042, 46.5)),  # 20
        (-69.4692, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8189074B2/embodiment-24")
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
