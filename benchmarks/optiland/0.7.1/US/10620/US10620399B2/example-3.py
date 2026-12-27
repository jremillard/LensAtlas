"""US10620399B2/example-3: zoom lens, 23 elements, 20.71 to 119.92 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, d14, d21, d24
    1: (20.71, 3.3, 1.05, 54.63, 13.18),
    2: (60.06, 3.31, 45.79, 8.29, 14.78),
    3: (119.92, 3.3, 62.89, 4.17, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    15: (0.0, -5.4302541e-07, 2.3244121e-08, -4.3760338e-10, 4.9556187e-12, -3.53629e-14, 1.555003e-16, -3.9877943e-19, 5.2706205e-22, -2.5738294e-25),
}  # fmt: skip


def rows(d14, d21, d24):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (179.7306, 2.8, (1.882997, 40.76)),  # 1
        (57.51902, 19.98932, None),
        (-182.56446, 2.2, (1.63246, 63.77)),
        (156.29712, 1.0, None),
        (89.75457, 4.58961, (1.92286, 18.9)),  # 5
        (161.94294, 6.83969, None),
        (227.04433, 2.2, (1.693717, 42.53)),
        (104.53646, 13.56898, (1.43875, 94.66)),
        (-104.79903, 8.44249, None),
        (88.91022, 2.2, (1.805181, 25.42)),  # 10
        (56.35834, 14.33676, (1.43875, 94.66)),
        (-212.00944, 0.57436, None),
        (90.10716, 6.9558, (1.695602, 59.05)),
        (-750.39403, d14, None),
        (59.64397, 1.2, (1.9027, 31)),  # 15
        (28.07287, 6.22761, None),
        (-55.23848, 1.2, (1.63246, 63.77)),
        (39.20503, 5.53307, None),
        (46.62148, 6.5808, (1.592701, 35.31)),
        (-34.36365, 1.2, (1.592824, 68.62)),  # 20
        (-260.67806, d21, None),
        (-44.46367, 1.2, (1.63246, 63.77)),
        (64.72532, 2.943, (1.625882, 35.7)),
        (-221.99664, d24, None),
        (INF, 1.6, None),  # 25: stop
        (225.29353, 2.92131, (1.9165, 31.6)),
        (-75.69537, 0.12, None),
        (33.19063, 7.43192, (1.496999, 81.54)),
        (-42.89577, 1.5, (1.918781, 36.12)),
        (127.40865, 6.99461, None),  # 30
        (40.56322, 7.82296, (1.749497, 35.28)),
        (-113.63622, 1.00008, None),
        (166.07425, 1.5, (1.900433, 37.37)),
        (18.9177, 6.77468, (1.695602, 59.05)),
        (-143.93112, 1.23445, None),  # 35
        (38.97329, 8.62046, (1.43875, 94.66)),
        (-28.03994, 2.0, (1.953748, 32.32)),
        (24.50898, 22.08922, None),
        (43.14369, 5.29015, (1.62827, 44.12)),
        (-162.61439, 0.0, None),  # 40
        (INF, 2.3, (1.51633, 64.14)),
        (INF, 31.88502, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10620399B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
    # From surface 40, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[39:-1])
    )
print(json.dumps(out))
