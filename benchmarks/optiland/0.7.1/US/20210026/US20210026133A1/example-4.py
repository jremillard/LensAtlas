"""US20210026133A1/example-4: zoom lens, 14 elements, 72.1 to 292.1 mm, f/4.71 to 6.49. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d12, d25
    1: (72.1, 4.707, 2.306, 32.727, 10.112, 43.294),
    2: (135, 4.863, 36.768, 21.603, 13.56, 45.652),
    3: (292.1, 6.494, 51.599, 2.157, 16.367, 70.374),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (93.841, 5.6, (1.5168, 63.88)),  # 1
        (-447.915, 0.2, None),
        (112.303, 1.7, (1.61155, 31.26)),
        (39.024, 8.0, (1.51742, 52.2)),
        (262.5, d5, None),  # 5
        (-239.035, 1.3, (1.6968, 55.52)),
        (20.159, 4.0, (1.80809, 22.74)),
        (61.046, 2.038, None),
        (-54.537, 1.4, (1.85026, 32.35)),
        (167.455, d10, None),  # 10
        (102.636, 3.4, (1.58913, 61.22)),
        (-68.899, d12, None),
        (39.218, 5.5, (1.497, 81.73)),
        (-39.212, 1.3, (1.85026, 32.35)),
        (207.543, 0.2, None),  # 15
        (51.63, 3.7, (1.48749, 70.31)),
        (-98.216, 0.9, None),
        (INF, 23.297, None),  # 18: stop
        (-79.941, 3.3, (1.801, 34.92)),
        (-17.991, 1.0, (1.7, 48.11)),  # 20
        (29.977, 2.0, None),
        (35.573, 3.5, (1.60342, 38.03)),
        (-52.781, 6.6996, None),
        (-20.538, 1.2, (1.7725, 49.62)),
        (-34.657, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20210026133A1/example-4")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
