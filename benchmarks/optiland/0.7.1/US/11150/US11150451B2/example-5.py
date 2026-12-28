"""US11150451B2/example-5: zoom lens, 14 elements, 51.5 to 242.48 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d24, d26
    1: (51.5, 4.49, 16.1, 1.2, 29.679, 20.216, 5.973, 12.228453),
    2: (146.99, 5.22, 5.5, 32.757, 9.845, 10.855, 23.393, 12.168203),
    3: (242.48, 6.35, 3.4, 39.155, 1.514, 1.386, 50.613, 12.238068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.8675e-06, -2.82414e-09, -5.58002e-12, -5.40323e-14),
}  # fmt: skip


def rows(d5, d12, d20, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (59.18642, 3.866, (1.62299, 58.1)),  # 1
        (106.62157, 0.15, None),
        (59.10574, 2.0, (1.90275, 36.3)),
        (36.52221, 7.578, (1.49782, 82.6)),
        (-659.38914, d5, None),  # 5
        (29.79653, 1.5, (1.72916, 54.6)),
        (25.16699, 7.18, None),
        (-88.47901, 1.5, (1.816, 46.6)),
        (55.88999, 1.662, None),
        (-43.8691, 1.5, (1.6516, 58.6)),  # 10
        (68.86771, 2.985, (1.80809, 22.7)),
        (-109.96417, d12, None),
        (INF, 1.0, None),  # 13: stop
        (25.79838, 3.809, (1.59201, 67)),
        (-279.37355, 17.406, None),  # 15
        (-247.49695, 1.5, (2.00069, 25.5)),
        (21.0107, 3.365, (1.49782, 82.6)),
        (-72.37303, 2.817, None),
        (51.6462, 3.167, (1.79504, 28.7)),
        (-54.87648, d20, None),  # 20
        (-383.32468, 3.902, (1.73537, 27.7)),
        (-22.63165, 0.334, None),
        (-22.44228, 1.5, (1.816, 46.6)),
        (52.43184, d24, None),
        (-66.76465, 1.5, (1.5168, 63.9)),  # 25
        (-190.01529, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-5")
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
