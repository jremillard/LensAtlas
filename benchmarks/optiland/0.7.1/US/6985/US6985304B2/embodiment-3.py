"""US6985304B2/embodiment-3: zoom lens, 7 elements, 5.9 to 11.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d12, d14; F/4 is assumed, no result depends on it
    1: (5.9, 4.0, 20.81, 2.18, 5.025321),
    2: (8.34, 4.0, 9.5, 4.4, 5.020238),
    3: (11.8, 4.0, 1.5, 7.57, 4.997989),
}


def rows(d5, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (25.221, 1.1, (1.834, 37.34)),  # 1
        (9.438, 2.8, None),
        (-35.638, 1.0, (1.63854, 55.45)),
        (9.548, 3.8, (1.834, 37.34)),
        (-100.053, d5, None),  # 5
        (INF, 0.5, None),  # 6: stop
        (5.156, 2.4, (1.7433, 49.22)),
        (-127.076, 1.8, None),
        (-5.504, 1.0, (1.78472, 25.72)),
        (5.05, 0.8, None),  # 10
        (10.318, 1.8, (1.7433, 49.22)),
        (-9.167, d12, None),
        (14.199, 2.0, (1.7433, 49.22)),
        (-62.25, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6985304B2/embodiment-3")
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
