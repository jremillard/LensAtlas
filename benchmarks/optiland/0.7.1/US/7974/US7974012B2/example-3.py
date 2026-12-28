"""US7974012B2/example-3: zoom lens, 17 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d24, d31
    1: (18.4, 3.7, 38.6, 1.79, 20.718, 2.032, 9.402, 38.399728),
    2: (54.0, 5.1, 14.0, 23.037, 7.77, 6.185, 5.249, 56.889225),
    3: (102.5, 5.9, 7.6, 34.787, 3.0, 7.782, 3.652, 67.198089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.2949, 2.55426e-06, -2.76351e-08, 2.3773e-11, -3.74852e-14),
    21: (-5.6845, -3.66407e-06, 2.99667e-08, 0.0, 0.0),
    28: (-0.0801, 1.1882e-05, 1.03377e-08, 1.69107e-11, -4.18115e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (168.5241, 1.8, (1.84666, 23.78)),  # 1
        (63.9191, 7.2344, (1.60311, 60.67)),
        (-300.0632, 0.1, None),
        (46.7411, 4.4, (1.6968, 55.52)),
        (136.3067, d5, None),  # 5
        (103.2719, 0.2, (1.55389, 38.09)),
        (90.0, 1.25, (1.83481, 42.72)),
        (11.9191, 5.6078, None),
        (-56.6965, 1.0, (1.83481, 42.72)),
        (30.5436, 0.3053, None),  # 10
        (21.3769, 5.4731, (1.84666, 23.78)),
        (-30.9544, 0.3, None),
        (-25.6945, 1.0, (1.83481, 42.72)),
        (127.3435, d14, None),
        (INF, 0.4, None),  # 15: stop
        (26.9094, 1.0, (1.80518, 25.43)),
        (14.3402, 4.1, (1.5168, 64.11)),
        (-54.4001, 0.2, None),
        (28.1865, 2.777, (1.49782, 82.56)),
        (-48.6011, d20, None),  # 20
        (-42.8743, 1.0, (1.8061, 40.94)),
        (15.6173, 2.4, (1.84666, 23.78)),
        (61.0904, 3.0, None),
        (INF, d24, None),
        (-18.2298, 1.0, (1.48749, 70.4)),  # 25
        (-33.1351, 0.1, None),
        (53.1321, 5.8599, (1.58913, 61.18)),
        (-19.876, 0.5, None),
        (49.8623, 7.25, (1.48749, 70.44)),
        (-15.8905, 1.4, (1.801, 34.96)),  # 30
        (-831.522, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974012B2/example-3")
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
