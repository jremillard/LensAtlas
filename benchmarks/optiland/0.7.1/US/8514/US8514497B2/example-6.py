"""US8514497B2/example-6: zoom lens, 5 elements, 5.15 to 14.61 mm, f/3.46 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.15, 3.46, 36.99, 10.64, 6.44, 1.002161),
    2: (9.88, 4.61, 21.44, 3.0, 9.81, 0.991626),
    3: (14.61, 5.76, 14.87, 0.3, 13.17, 0.999376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.54342e-04, 4.89477e-07, 3.77782e-07, -6.13793e-09),
    5: (-1.76777, 5.42742e-03, 4.23089e-04, -7.92812e-05, 1.52723e-05),
    6: (0.0, 2.47308e-03, 7.79563e-04, -2.17598e-04, 2.93527e-05),
    8: (-0.0139105, 4.29239e-03, 3.58741e-04, 4.10427e-05, 6.0976e-05),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (147.55, 0.8, (2.095, 29.4)),  # 1: stop
        (5.966, 1.41, None),
        (10.52, 1.4, (2.10225, 16.8)),
        (29.393, d4, None),
        (3.467, 1.6, (1.6968, 55.5)),  # 5
        (-22.657, 0.08, None),
        (20.81, 0.8, (1.84666, 23.8)),
        (4.178, 0.51, None),
        (-6.301, 0.8, (1.48749, 70.2)),
        (-4.842, d10, None),  # 10
        (INF, 1.0, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514497B2/example-6")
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
