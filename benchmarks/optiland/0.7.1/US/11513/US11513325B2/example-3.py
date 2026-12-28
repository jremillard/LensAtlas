"""US11513325B2/example-3: zoom lens, 17 elements, 31.488 to 43.168 mm, f/2.5 to 2.53. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 4000.0
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d13, d19, d37, d43
    1: (31.4881, 2.49951, 29.6093, 77.094, 2.0, 16.5, 1.010373),
    2: (36.8327, 2.50704, None, 44.306, 32.3714, 19.1165, 1.016103),
    3: (43.168, 2.52632, None, 3.0, 54.4914, 24.5049, 0.99714),
}


def rows(d13, d19, d37, d43):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (92.3991, 3.5, (1.80518, 25.5)),  # 1
        (49.7852, 8.9525, None),
        (99.5808, 10.5095, (1.738, 32.3)),
        (-423.5217, 0.2, None),
        (130.7178, 2.8, (1.48749, 70.2)),  # 5
        (46.5395, 10.4768, None),
        (-326.4219, 2.5, (1.497, 81.6)),
        (57.9015, 12.8074, None),
        (-50.1934, 2.5, (1.497, 81.6)),
        (140.3953, 8.4902, None),  # 10
        (147.8611, 14.3505, (1.59349, 67)),
        (-63.205, 15.7634, None),
        (INF, d13, None),
        (52.4128, 2.7925, (1.497, 81.6)),
        (64.3855, 4.6148, None),  # 15
        (155.5938, 2.2, (1.56732, 42.8)),
        (55.8277, 1.5709, None),
        (69.3515, 7.1191, (1.497, 81.6)),
        (-190.6062, d19, None),
        (INF, 2.7471, None),  # 20: stop
        (-66.5402, 2.0, (1.48749, 70.2)),
        (98.0923, 2.828, None),
        (234.451, 3.5415, (1.5927, 35.4)),
        (-146.72, 12.0798, None),
        (INF, 28.9615, None),  # 25
        (1899.4562, 5.8114, (1.5927, 35.4)),
        (-90.8876, 15.9604, None),
        (69.4898, 9.9546, (1.4586, 90.2)),
        (-154.0264, 0.9152, None),
        (-240.9081, 2.2, (1.83481, 42.7)),  # 30
        (63.185, 3.4101, None),
        (132.8991, 10.2315, (1.437, 95.1)),
        (-63.9689, 1.0159, None),
        (-58.8959, 2.2, (1.738, 32.3)),
        (-125.6459, 0.2, None),  # 35
        (86.6943, 11.0018, (1.4586, 90.2)),
        (-97.3442, d37, None),
        (INF, 91.0, (1.5168, 64.2)),
        (INF, 1.0, None),
        (INF, 1.0, (1.47401, 65.4)),  # 40
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),
        (INF, d43, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11513325B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, angle or 0.0, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0))
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
