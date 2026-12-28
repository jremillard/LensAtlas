"""US7773312B2/example-2: zoom lens, 7 elements, 4.3 to 18 mm, f/2.63 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.3, 2.63, 40.54, 12.34, 2.16, 5.1),
    2: (10.74, 4.2, 19.84, 3.32, 11.62, 3.7),
    3: (18.0, 5.95, 12.15, 0.83, 20.89, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.71894, -1.33587e-04, 5.2719e-06, -8.73981e-08, 1.83065e-10),
    2: (-1.78837, 1.54244e-03, -2.9567e-05, 2.38979e-06, -6.77117e-08),
    6: (-0.509847, -1.02684e-04, 2.12167e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (28.181, 1.5, (1.883, 40.8)),  # 1
        (4.41, 2.16, None),
        (7.925, 1.7, (1.94595, 18)),
        (12.422, d4, None),
        (INF, -0.53, None),  # 5: stop
        (4.542, 2.06, (1.8061, 40.9)),
        (99.999, 0.6, (1.69895, 30.1)),
        (4.065, 0.6, None),
        (14.868, 0.6, (1.76182, 26.5)),
        (4.879, 2.0, (1.63854, 55.4)),  # 10
        (-9.583, d11, None),
        (35.415, 1.4, (1.63854, 55.4)),
        (-41.083, d13, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7773312B2/example-2")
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
