"""US8922903B2/example-10: zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d23, d27
    1: (1.0, 2.2, 0.5628, 0.1018, 0.5401, 0.0209, 0.1283, -0.000109),
    2: (1.304, 2.46, 0.3013, 0.1937, 0.5203, 0.159, 0.1796, -0.000115),
    3: (1.7, 2.95, 0.0877, 0.2291, 0.3564, 0.3857, 0.295, -0.000094),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (0.8593, 0.1359, (1.8061, 33.27)),  # 1: stop
        (8.1692, 0.1591, None),
        (5.9126, 0.0429, (1.65844, 50.88)),
        (0.5848, 0.0922, None),
        (-1.2483, 0.0257, (1.72342, 37.95)),  # 5
        (1.9907, d6, None),
        (-2.882, 0.0319, (1.60342, 38.03)),
        (0.679, 0.1336, (1.618, 63.33)),
        (-0.8973, 0.0028, None),
        (1.0606, 0.065, (1.713, 53.87)),  # 10
        (6.013, d11, None),
        (-0.8459, 0.0268, (1.72342, 37.95)),
        (-8.2695, 0.0723, (1.497, 81.54)),
        (-1.0391, d14, None),
        (1.2046, 0.0628, (1.48749, 70.23)),  # 15
        (-2.7628, d16, None),
        (1.0533, 0.0783, (1.8, 29.84)),
        (-1.9106, 0.073, None),
        (-1.8814, 0.0234, (1.51742, 52.43)),
        (0.4377, 0.1042, None),  # 20
        (-0.4175, 0.0194, (1.7552, 27.51)),
        (0.7492, 0.1574, (1.62041, 60.29)),
        (-0.5433, d23, None),
        (1.3144, 0.098, (1.74, 28.3)),
        (-1.6688, 0.2821, None),  # 25
        (INF, 0.4296, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922903B2/example-10")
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
