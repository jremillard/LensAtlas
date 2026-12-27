"""US8503093B2/example-1: zoom lens, 6 elements, 4.11 to 19.37 mm, f/2.75 to 7.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.11, 2.75, 40.07, 12.195, 3.709, 1.456),
    2: (8.92, 4.14, None, 4.524, 8.363, 1.636),
    3: (19.37, 7.16, None, 0.971, 18.975, 2.092),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.4923, -3.0012e-04, -8.0514e-05, 5.1207e-06, -8.8966e-08),
    4: (0.0, -6.7682e-04, -3.727e-05, 2.114e-06, 3.0494e-08),
    6: (-0.9605, -1.0692e-04, 0.0, 0.0, 0.0),
    7: (-5.5, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 7.6262e-04, -3.1283e-05, 9.2829e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-53.7096, 0.65, (1.755, 52.34)),  # 1
        (4.5989, 1.1, None),
        (9.5753, 2.0, (1.6074, 27)),
        (227.121, d4, None),
        (INF, -0.4, None),  # 5: stop
        (4.7065, 1.6, (1.49589, 82.24)),
        (-9.3977, 0.1, None),
        (4.4565, 1.45, (1.83481, 42.73)),
        (42.735, 0.4, (1.90366, 31.27)),
        (2.7198, d10, None),  # 10
        (200.0, 1.7, (1.53153, 55.95)),
        (-8.303, d12, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.3, None),
        (INF, 0.5, (1.5168, 63.88)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-1")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
