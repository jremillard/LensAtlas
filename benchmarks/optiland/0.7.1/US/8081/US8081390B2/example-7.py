"""US8081390B2/example-7: zoom lens, 16 elements, 82.4 to 388.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d18, d20, d25, d28; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 4.7, 20.1, 10.67, 49.33, 29.01, 42.308839),
    2: (200.0, 4.0, 46.24, 12.05, 18.72, 36.64, 17.69, 66.32236),
    3: (388.2, 4.0, 65.78, 2.1, 28.66, 40.26, 3.74, 76.677391),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (210.0261, 3.6, (1.79504, 28.7)),  # 1
        (108.061, 9.5, (1.49782, 82.6)),
        (-289.7806, 0.2, None),
        (89.095, 7.7, (1.49782, 82.6)),
        (500.5026, d5, None),  # 5
        (-391.4927, 1.8, (1.83481, 42.7)),
        (85.9119, 4.0, None),
        (-125.7195, 1.7, (1.72916, 54.7)),
        (48.2861, 5.0, (1.7847, 26.3)),
        (-158.0961, 5.2, None),  # 10
        (-75.2204, 2.0, (1.734, 51.5)),
        (149.3048, d12, None),
        (70.071, 5.5, (1.60311, 60.7)),
        (4661.8783, 0.2, None),
        (145.0522, 5.2, (1.49782, 82.6)),  # 15
        (-54.0568, 2.0, (1.80809, 22.8)),
        (-69.0322, 1.6, None),
        (INF, d18, None),  # 18: stop
        (-36.9445, 2.5, (1.48749, 70.5)),
        (-64.3707, d20, None),  # 20
        (178.9643, 2.9, (1.48749, 70.5)),
        (-80.2954, 0.2, None),
        (57.3464, 5.1, (1.48749, 70.5)),
        (-49.2038, 1.5, (1.80518, 25.4)),
        (-129.8402, d25, None),  # 25
        (-200.1086, 4.0, (1.80518, 25.4)),
        (-30.0256, 1.4, (1.795, 45.3)),
        (54.313, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8081390B2/example-7")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
