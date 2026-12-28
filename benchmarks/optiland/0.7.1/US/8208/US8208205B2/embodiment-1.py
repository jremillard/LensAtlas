"""US8208205B2/embodiment-1: zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.45, 3.29, 31.03, 12.73, 9.0, 1.018448),
    2: (12.42, 4.44, 17.35, 3.45, 13.51, 1.025523),
    3: (18.38, 5.6, 11.92, 0.2, 18.01, 1.037243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.402199, -1.41178e-04, -1.83832e-06, -1.15962e-07, -1.27363e-08),
    3: (-5.26684, 4.03541e-04, 1.47163e-06, -1.20687e-07, 1.06321e-10),
    5: (0.0129692, 3.15179e-04, 4.746e-05, -1.50081e-06, 2.97778e-07),
    6: (0.0, 2.35966e-03, -1.91681e-05, 0.0, 0.0),
    8: (-0.671535, 5.34148e-04, 1.62007e-04, -1.11914e-06, 1.92201e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-42.804, 1.0, (1.864, 40.6)),  # 1
        (7.144, 1.68, None),
        (13.361, 1.7, (1.9211, 22.4)),
        (55.36, d4, None),
        (4.9, 1.9, (1.76802, 49.2)),  # 5: stop
        (-98.8, 0.13, None),
        (38.88, 0.9, (1.84666, 23.8)),
        (5.665, 0.6, None),
        (-11.172, 0.7, (1.59201, 67)),
        (-5.927, d10, None),  # 10
        (INF, 1.94, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-1")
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
