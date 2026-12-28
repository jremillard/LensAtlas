"""US8964301B2/example-4: zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 129.727
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d15, d17, d26, d30
    1: (1.0, 2.0, 0.769, 3.059, 0.375, 0.059, -0.001439),
    2: (1.19, 2.39, 0.321, 2.449, 1.222, 0.268, -0.001032),
    3: (1.29, 2.57, 0.16, 2.116, 1.622, 0.363, -0.001733),
}


def rows(d11, d15, d17, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (4.065, 0.613, (1.7725, 49.6)),  # 1: stop
        (10.528, 0.011, None),
        (3.098, 0.119, (1.788, 47.37)),
        (1.568, 0.589, None),
        (5.811, 0.113, (1.788, 47.37)),  # 5
        (1.998, 0.499, None),
        (-4.878, 0.092, (1.8467, 23.78)),
        (4.105, 0.818, None),
        (-2.457, 0.103, (1.7292, 54.68)),
        (-16.178, 0.532, (1.5174, 52.43)),  # 10
        (-2.172, d11, None),
        (295.047, 0.435, (1.834, 37.16)),
        (-5.88, 0.011, None),
        (4.539, 0.255, (1.804, 46.57)),
        (27.375, d15, None),  # 15
        (6.83, 0.224, (1.497, 81.54)),
        (-6.762, d17, None),
        (2.414, 0.213, (1.5955, 39.24)),
        (1.541, 0.147, None),
        (11.336, 0.191, (1.5163, 64.14)),  # 20
        (-3.395, 0.119, None),
        (-1.373, 0.073, (1.801, 34.97)),
        (2.875, 0.418, (1.497, 81.54)),
        (-2.143, 0.073, None),
        (6.904, 0.524, (1.497, 81.54)),  # 25
        (-1.887, d26, None),
        (5.08, 0.378, (1.5163, 64.14)),
        (-4.763, 0.931, None),
        (INF, 1.623, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8964301B2/example-4")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
