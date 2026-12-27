"""US8325425B2/table-30: zoom lens, 8 elements, 6.798 to 44.471 mm, f/3.36 to 4.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7983, 3.35579, 32.0536, 0.6, 15.2623, 2.5571, 7.2306, 0.500773),
    2: (17.3298, 3.99862, None, 11.6273, 4.7479, 3.4896, 9.7337, 0.529041),
    3: (44.4713, 4.53813, None, 24.8265, 1.45, 12.7618, 2.5063, 0.506608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.16573e-06, 3.73564e-10, 0.0, 0.0),
    4: (0.0, 4.11218e-05, 4.14113e-07, 0.0, 0.0),
    5: (-2.55557, 1.78988e-03, -2.05242e-05, 4.89013e-07, 9.76558e-10),
    9: (-0.457612, 8.64666e-05, 3.31418e-05, -6.94709e-06, 6.20715e-07),
    14: (0.0, 3.07143e-05, 2.65662e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (23.92026, 0.8, (2.0017, 20.6)),  # 1
        (17.2385, 2.5, (1.8042, 46.5)),
        (91.93466, d3, None),
        (-86.26322, 1.0, (1.85976, 40.6)),
        (5.30963, 1.0957, None),  # 5
        (7.43523, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.78659, 2.1, (1.77377, 47.2)),
        (10.28002, 0.8, (1.92286, 20.9)),  # 10
        (4.30394, 0.5, None),
        (11.80608, 1.5, (1.8042, 46.5)),
        (-41.97623, d13, None),
        (18.2336, 1.8, (1.8042, 46.5)),
        (449.2061, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325425B2/table-30")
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
