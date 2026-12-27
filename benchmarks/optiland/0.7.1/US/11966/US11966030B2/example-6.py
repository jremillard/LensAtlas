"""US11966030B2/example-6: zoom lens, 12 elements, 36.06 to 67.92 mm, f/4.84 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d17, d21
    1: (36.06, 4.84, 21.567, 2.561, 3.376),
    2: (49.453, 5.3, 9.713, 3.716, 11.306),
    3: (67.92, 5.77, 1.489, 4.721, 23.039),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    13: (0.0, 1.0426306e-04, -2.5911222e-06, -1.3693691e-07, 7.2961792e-08, -2.0983661e-08, 1.3814194e-09, -2.1618987e-11),
    14: (0.0, 1.7318619e-04, -4.3440832e-06, 7.6826995e-07, -9.2639546e-08, 2.535379e-09, -3.5684015e-10, 2.62144e-11),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (39.98959, 1.85, (1.74, 28.3)),  # 1
        (24.37501, 3.848, None),
        (54.94631, 1.0, (1.552, 70.73)),
        (20.66326, 6.032, None),
        (-208.9287, 1.01, (1.51742, 52.43)),  # 5
        (21.63078, 7.285, (1.91082, 35.25)),
        (268.18627, 2.943, None),
        (-61.85589, 1.039, (1.48749, 70.42)),
        (-205.40726, d9, None),
        (INF, 1.0, None),  # 10: stop
        (16.30809, 5.105, (1.497, 81.59)),
        (-37.42224, 0.1, None),
        (-54.52659, 1.25, (1.58313, 59.38)),
        (-204.8714, 4.643, None),
        (-255.75168, 1.0, (1.744, 44.79)),  # 15
        (17.51443, 6.989, (1.47329, 78.16)),
        (-17.66529, d17, None),
        (235.18307, 3.75, (1.48749, 70.44)),
        (26.85953, 10.841, None),
        (-18.1075, 1.5, (1.74, 28.3)),  # 20
        (-39.64836, d21, None),
        (92.47888, 11.342, (1.84666, 23.78)),
        (-194.68781, 12.645, None),
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.123, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11966030B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
print(json.dumps(out))
