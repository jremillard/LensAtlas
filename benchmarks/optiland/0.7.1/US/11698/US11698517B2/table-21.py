"""US11698517B2/table-21: zoom lens, 20 elements, 103 to 187.6 mm, f/2.9 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, object distance, d5, d14, d16, d27, d30, d32, d38
    1: (103.0, 2.9, 11.9, INF, 1.528, 58.612, 1.0, 10.551, 41.491, 18.372, 1.000686),
    2: (200.0, 3.6, 6.0, INF, 28.745, 23.382, 9.012, 14.035, 50.628, 5.75, 1.002459),
    3: (292.0, 4.1, 4.1, INF, 41.231, 2.0, 17.908, 10.471, 57.873, 2.07, 1.000067),
    4: (96.53, 2.9, 11.9, 939.77, 1.528, 58.612, 1.0, 11.788, 34.07, 24.556, 1.000217),
    5: (158.13, 3.5, 6.3, 939.77, 28.745, 23.382, 9.012, 19.63, 26.324, 24.46, 0.999811),
    6: (187.6, 4.1, 4.4, 939.77, 41.231, 2.0, 17.908, 24.175, 14.824, 31.415, 1.000295),
}


def rows(d5, d14, d16, d27, d30, d32, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (193.512, 2.4, (1.90366, 31.3)),  # 1
        (82.686, 10.18, (1.497, 81.6)),
        (-451.165, 0.2, None),
        (72.421, 8.78, (1.437, 95.1)),
        (549.259, d5, None),  # 5
        (141.133, 5.05, (1.85478, 24.8)),
        (-421.355, 2.134, None),
        (20392.485, 2.8, (1.57501, 41.5)),
        (66.706, 5.0, None),
        (-226.826, 1.6, (1.59349, 67)),  # 10
        (57.892, 3.5, (1.84666, 23.8)),
        (132.431, 4.735, None),
        (-68.309, 1.5, (1.58267, 46.5)),
        (116.51, d14, None),
        (131.781, 6.459, (1.741, 52.7)),  # 15
        (-83.245, d16, None),
        (78.287, 8.43, (1.437, 95.1)),
        (-56.31, 1.3, (1.72, 50.2)),
        (2545.556, 3.585, None),
        (INF, 4.0, None),  # 20: stop
        (-143.686, 1.8, (1.7495, 35.3)),
        (125.656, 2.433, None),
        (102.485, 1.3, (1.85478, 24.8)),
        (43.003, 7.2, (1.6968, 55.5)),
        (-114.001, 0.2, None),  # 25
        (56.611, 3.576, (1.90043, 37.4)),
        (96.667, d27, None),
        (-236.335, 3.33, (1.84666, 23.8)),
        (-41.24, 0.8, (1.65412, 39.7)),
        (40.597, d30, None),  # 30
        (118.655, 4.642, (1.59349, 67)),
        (-105.336, d32, None),
        (-73.711, 1.5, (1.883, 40.8)),
        (155.486, 6.11, None),
        (85.318, 5.62, (1.72825, 28.5)),  # 35
        (-162.178, 16.011, None),
        (INF, 1.5, (1.51633, 64.1)),
        (INF, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US11698517B2/table-21")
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 36, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[35:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
