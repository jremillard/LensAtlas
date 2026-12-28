"""US9116331B2/example-4: zoom lens, 18 elements, 47.514 to 59.393 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d12, d18, d20, d22, d24
    1: (47.514, 3.401, 21.459, 97.952, 4.376, 3.04, 22.573, 3.837),
    2: (52.793, 3.401, 19.446, 84.823, 25.939, 3.089, 13.773, 4.155),
    3: (59.393, 3.4, 17.401, 72.952, 47.811, 3.0, 3.0, 5.016),
}


def rows(d12, d18, d20, d22, d24):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (253.74, 13.058, (1.5168, 64.2)),  # 1
        (-909.688, 0.3, None),
        (782.738, 7.0, (1.497, 81.61)),
        (92.067, 15.706, None),
        (834.102, 4.0, (1.497, 81.61)),  # 5
        (125.184, 29.774, None),
        (-69.594, 5.0, (1.60342, 38)),
        (1088.314, 4.617, None),
        (-1133.268, 23.718, (1.7725, 49.65)),
        (-87.531, 60.198, None),  # 10
        (68.027, 6.422, (1.6727, 32.17)),
        (79.601, d12, None),
        (-105.942, 3.0, (1.56883, 56.04)),
        (63.75, 2.131, None),
        (67.186, 15.612, (1.497, 81.61)),  # 15
        (-109.671, 0.3, None),
        (173.604, 7.318, (1.497, 81.61)),
        (-298.846, d18, None),
        (-82.905, 2.0, (1.497, 81.61)),
        (155.543, d20, None),  # 20
        (107.858, 3.47, (1.6727, 32.17)),
        (155.7, d22, None),
        (71.507, 4.013, (1.6727, 32.17)),
        (141.972, d24, None),
        (INF, 60.617, None),  # 25: stop
        (-48.837, 2.193, (1.8061, 40.73)),
        (411.927, 2.614, None),
        (2356.531, 10.595, (1.497, 81.61)),
        (-55.499, 0.3, None),
        (185.845, 11.34, (1.497, 81.61)),  # 30
        (-92.2, 0.3, None),
        (132.984, 3.0, (1.7433, 49.23)),
        (88.416, 4.124, None),
        (136.765, 8.615, (1.497, 81.61)),
        (-306.015, 0.3, None),  # 35
        (109.334, 7.049, (1.497, 81.61)),
        (600.954, 24.536, None),
        (INF, 116.5, (1.5168, 64.2)),
        (INF, 5.0, None),
        (INF, 3.0, (1.48749, 70.45)),  # 40
        (INF, 0.5, None),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9116331B2/example-4")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
