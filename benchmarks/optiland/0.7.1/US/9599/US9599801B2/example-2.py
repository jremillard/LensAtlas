"""US9599801B2/example-2: zoom lens, 20 elements, 10 to 15 mm, f/2.51 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d19, d24, d26, d35
    1: (10.0, 2.51, 23.299, 43.063, 3.02, 0.405),
    2: (11.5, 2.6, 15.417, 39.428, 9.326, 5.616),
    3: (13.0, 2.7, 9.781, 34.377, 15.526, 10.102),
    4: (15.0, 3.0, 4.624, 26.341, 22.691, 16.131),
}


def rows(d19, d24, d26, d35):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (51.653, 8.669, (1.59551, 39.24)),  # 1: stop
        (114.132, 0.227, None),
        (39.824, 1.963, (1.7725, 49.6)),
        (22.847, 6.922, None),
        (45.943, 1.661, (1.7725, 49.6)),  # 5
        (21.397, 7.533, None),
        (INF, 1.397, (1.90366, 31.31)),
        (29.158, 11.568, None),
        (91.536, 1.51, (1.80518, 25.42)),
        (29.977, 10.331, (1.6134, 44.27)),  # 10
        (-41.596, 0.192, None),
        (560.244, 1.359, (1.6968, 55.53)),
        (67.172, 10.576, None),
        (-268.522, 5.653, (1.51742, 52.43)),
        (-31.314, 3.765, None),  # 15
        (-40.761, 3.149, (1.48749, 70.24)),
        (-28.809, 0.234, None),
        (-40.05, 1.095, (1.59282, 68.62)),
        (53.556, d19, None),
        (610.86, 1.246, (1.59282, 68.62)),  # 20
        (38.795, 4.879, (1.57501, 41.5)),
        (-90.838, 5.635, None),
        (47.803, 2.278, (1.6727, 32.1)),
        (134.303, d24, None),
        (59.352, 3.301, (1.48749, 70.24)),  # 25
        (-156.456, d26, None),
        (-95.323, 0.831, (1.83481, 42.72)),
        (21.394, 0.014, None),
        (21.526, 7.57, (1.48749, 70.24)),
        (-14.251, 0.018, None),  # 30
        (-14.195, 3.471, (1.804, 46.58)),
        (79.977, 4.715, (1.48749, 70.24)),
        (-27.461, 3.668, None),
        (353.489, 7.987, (1.497, 81.61)),
        (-25.739, d35, None),  # 35
        (64.802, 3.595, (1.497, 81.61)),
        (-209.584, 10.0, None),
        (INF, 52.0, (1.51633, 64.14)),
        (INF, 3.0, (1.50847, 61.19)),
        (INF, 3.74, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9599801B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
print(json.dumps(out))
