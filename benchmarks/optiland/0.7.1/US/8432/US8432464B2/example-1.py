"""US8432464B2/example-1: zoom lens, 13 elements, 5.14 to 48.86 mm, f/3.91 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d19
    1: (5.14, 3.91, 40.71, 1.0, 15.07, 7.09, 4.12),
    2: (15.64, 5.7, None, 9.52, 6.54, 3.01, 8.1),
    3: (48.86, 6.83, None, 15.55, 0.5, 2.64, 8.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.25479e-08, 6.41668e-08, 4.95792e-10),
    6: (0.0, -5.33163e-06, -4.27108e-08, 7.27512e-10),
    7: (0.0, -1.87524e-05, -1.73513e-07, -1.2591e-10),
    9: (-0.057, 8.81519e-04, 2.11573e-05, -1.27622e-06),
    10: (0.0, -1.49369e-04, 3.61056e-05, -1.63559e-06),
    14: (1.844, -4.00279e-04, -9.91698e-06, 1.10163e-07),
    15: (3.153, 2.65249e-05, -6.76979e-06, 3.90433e-07),
    17: (-2.246, -1.89961e-04, 8.77333e-08, 2.68828e-07),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (98.092, 0.5, (2.00069, 25.46)),  # 1
        (14.641, 2.6, None),
        (INF, 12.0, (1.90366, 31.32)),
        (INF, 0.21, None),
        (443.612, 1.66, (1.7432, 49.34)),  # 5
        (-24.098, 0.2, None),
        (15.703, 2.85, (1.497, 81.54)),
        (-38.559, d8, None),
        (-8.106, 0.3, (1.902, 25.1)),
        (9.383, 0.5, None),  # 10
        (15.787, 2.1, (1.94595, 17.98)),
        (-7.628, 0.3, (1.883, 40.76)),
        (17.076, d13, None),
        (9.821, 1.6, (1.61881, 63.85)),
        (-85.122, 0.2, None),  # 15
        (INF, d16, None),  # 16: stop
        (14.967, 3.17, (1.497, 81.54)),
        (-5.729, 0.3, (1.85026, 32.27)),
        (-9.05, d19, None),
        (38631.547, 0.3, (2.00069, 25.46)),  # 20
        (4.131, 2.73, (1.51633, 64.14)),
        (2427.864, 5.51, None),
        (191677.874, 0.3, (1.788, 47.37)),
        (15.097, 2.47, (2.00178, 19.32)),
        (-15.327, 0.2, None),  # 25
        (INF, 0.5, (1.5488, 67)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432464B2/example-1")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
