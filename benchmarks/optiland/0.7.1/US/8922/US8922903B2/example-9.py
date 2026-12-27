"""US8922903B2/example-9: zoom lens, 14 elements, 1 to 1.7 mm, f/2.21 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d15, d17, d23, d27
    1: (1.0, 2.21, 0.5726, 0.0998, 0.3747, 0.0244, 0.1278, -0.000013),
    2: (1.304, 2.46, 0.3167, 0.2352, 0.3924, 0.0922, 0.1629, -0.000086),
    3: (1.7, 2.83, 0.077, 0.3502, 0.2866, 0.2503, 0.2352, -0.000018),
}


def rows(d6, d11, d15, d17, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (1.24, 0.1351, (1.8061, 33.27)),  # 1: stop
        (10.957, 0.3698, None),
        (6.9015, 0.0298, (1.7725, 49.6)),
        (0.7109, 0.0767, None),
        (-1.2524, 0.0388, (1.72342, 37.95)),  # 5
        (5.8022, d6, None),
        (INF, 0.0426, (1.60342, 38.03)),
        (0.6065, 0.1239, (1.618, 63.33)),
        (-1.2497, 0.0028, None),
        (1.8075, 0.0603, (1.6968, 55.53)),  # 10
        (-3.858, d11, None),
        (-0.8744, 0.0299, (1.60342, 38.03)),
        (-20.801, 0.0383, None),
        (2.4173, 0.0626, (1.62041, 60.29)),
        (-2.4173, d15, None),  # 15
        (1.0715, 0.061, (1.497, 81.54)),
        (-2.5246, d17, None),
        (1.5341, 0.0854, (1.8, 29.84)),
        (-0.6905, 0.0427, (1.53172, 48.84)),
        (0.4145, 0.139, None),  # 20
        (-0.3742, 0.0285, (1.74, 28.3)),
        (0.6129, 0.1553, (1.62299, 58.16)),
        (-0.5052, d23, None),
        (0.8528, 0.0865, (1.80518, 25.42)),
        (-9.3214, 0.2907, None),  # 25
        (INF, 0.4269, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922903B2/example-9")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
