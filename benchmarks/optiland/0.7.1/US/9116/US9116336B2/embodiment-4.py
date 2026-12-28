"""US9116336B2/embodiment-4: zoom lens, 18 elements, 30 to 135 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d15, d20, d23, d34
    1: (30.0, 3.5, 26.26, 0.7, 52.42, 2.84, 15.56, 44.042075),
    2: (75.0, 3.5, 11.16, 28.43, 23.67, 9.16, 10.25, 44.059963),
    3: (135.0, 3.5, 6.26, 42.91, 6.5, 8.43, 13.68, 44.019984),
}


def rows(d8, d15, d20, d23, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (286.694, 3.2, (1.80518, 25.4)),  # 1
        (100.851, 1.11, None),
        (116.162, 8.57, (1.43875, 94.9)),
        (-6296.342, 0.15, None),
        (91.855, 8.54, (1.59522, 67.7)),  # 5
        (439.011, 0.15, None),
        (78.714, 8.27, (1.72916, 54.7)),
        (274.912, d8, None),
        (476.049, 1.5, (1.883, 40.8)),
        (22.257, 7.11, None),  # 10
        (-55.651, 1.4, (1.72916, 54.7)),
        (100.654, 0.22, None),
        (43.65, 7.51, (1.7552, 27.5)),
        (-48.356, 1.3, (1.83481, 42.7)),
        (-223.744, d15, None),  # 15
        (-457.817, 4.46, (1.618, 63.3)),
        (-46.659, 0.15, None),
        (50.791, 5.51, (1.58913, 61.1)),
        (-31.728, 1.4, (1.80518, 25.4)),
        (-72.556, d20, None),  # 20
        (-73.912, 2.99, (1.84666, 23.8)),
        (-25.57, 1.2, (1.83481, 42.7)),
        (100.723, d23, None),
        (INF, 6.63, None),  # 24: stop
        (17.734, 3.73, (1.497, 81.5)),  # 25
        (20.576, 6.57, None),
        (41.633, 2.0, (1.8, 29.8)),
        (29.28, 7.62, None),
        (52.584, 3.94, (1.59349, 67)),
        (-36.012, 2.5, None),  # 30
        (-21.028, 1.5, (1.84666, 23.8)),
        (-29.449, 2.0, None),
        (22.8, 2.94, (1.43875, 94.9)),
        (21.249, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9116336B2/embodiment-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
