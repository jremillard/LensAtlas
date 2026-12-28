"""US9250425B2/embodiment-1: zoom lens, 11 elements, 18.55 to 53.405 mm, f/3.59 to 5.74. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17
    1: (18.55, 3.59, 39.13, 34.227, 4.903, 2.492, 1.903),
    2: (31.477, 4.62, 24.79, 17.643, 2.328, 1.501, 22.052),
    3: (53.405, 5.74, 14.88, 1.2, 3.617, 4.095, 34.613),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.25e-05, -7.58e-08, 1.5e-10),
    4: (0.0, 1.32e-05, -8.8e-08, 2.65e-11),
    7: (0.0, -2.03e-05, -2e-08, 6.03e-10),
    8: (0.0, 1.51e-05, 8.77e-08, 8.92e-11),
    12: (0.0, -4.3e-05, 1.51e-08, -7.98e-10),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (46.336, 1.2, (1.72916, 54.67)),  # 1
        (17.377, 7.021, None),
        (231.666, 1.2, (1.58313, 59)),
        (21.665, 4.096, None),
        (26.995, 3.811, (1.8061, 33.27)),  # 5
        (70.117, d6, None),
        (16.358, 3.432, (1.68997, 53)),
        (-72.661, 0.872, None),
        (95.614, 0.8, (1.6727, 32.17)),
        (18.418, 2.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (43.117, 1.0, (1.68475, 31.22)),
        (17.933, 4.27, (1.497, 81.61)),
        (-17.933, d14, None),
        (-147.518, 1.541, (1.84666, 23.78)),  # 15
        (-23.382, 1.0, (1.80611, 40.73)),
        (27.038, d17, None),
        (132.937, 2.731, (1.72916, 54.67)),
        (-53.118, 1.0, (1.69895, 30.05)),
        (-348.465, 18.0, None),  # 20
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 3.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250425B2/embodiment-1")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
