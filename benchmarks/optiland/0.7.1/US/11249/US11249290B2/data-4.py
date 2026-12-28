"""US11249290B2/data-4: zoom lens, 12 elements, 13.93 to 48.5 mm, f/5.6 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20
    1: (13.93, 5.6, 12.15, 0.6, 11.83, 9.49, 2.41),
    2: (48.5, 6.3, 3.54, 11.68, 0.75, 3.0, 8.91),
}


def rows(d5, d10, d16, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (22.738, 0.92, (1.60311, 60.6)),  # 1
        (46.884, 0.15, None),
        (14.448, 0.45, (1.85478, 24.8)),
        (10.573, 1.63, (1.48749, 70.2)),
        (217.638, d5, None),  # 5
        (218.923, 0.4, (1.7725, 49.6)),
        (12.813, 0.84, None),
        (-9.498, 0.4, (1.7725, 49.6)),
        (90.407, 0.94, (1.95906, 17.5)),
        (-27.553, d10, None),  # 10
        (INF, 0.2, None),  # 11: stop
        (17.92, 1.74, (1.60311, 60.6)),
        (-6.487, 0.4, (2.001, 29.1)),
        (-12.55, 0.2, None),
        (30.857, 1.03, (1.48749, 70.2)),  # 15
        (-26.736, d16, None),
        (20.745, 1.41, (1.53172, 48.8)),
        (-9.069, 1.46, None),
        (-6.37, 0.4, (1.6968, 55.5)),
        (13.959, d20, None),  # 20
        (-15.0, 0.5, (1.48749, 70.2)),
        (-20.0, 1.0, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11249290B2/data-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
