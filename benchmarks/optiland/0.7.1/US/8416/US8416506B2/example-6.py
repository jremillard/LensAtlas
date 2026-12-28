"""US8416506B2/example-6: zoom lens, 21 elements, 71.4 to 196 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d7, d15, d20, d22, d38
    1: (71.4, 2.89, 2.054, 25.896, 5.289, 19.899, 53.787),
    2: (135, 2.89, 23.103, 13.196, 12.53, 4.308, 53.787),
    3: (196, 2.89, 30.776, 2.011, 16.871, 3.48, 53.787),
}


def rows(d7, d15, d20, d22, d38):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (381.302, 2.5, (1.795041, 28.69)),  # 1
        (106.425, 8.8, (1.49782, 82.52)),
        (-1149.1256, 0.1, None),
        (98.2127, 8.5, (1.49782, 82.52)),
        (-1919.418, 0.1, None),  # 5
        (66.6347, 8.5, (1.49782, 82.52)),
        (293.0617, d7, None),
        (228.7827, 2.1, (1.816, 46.62)),
        (33.2041, 10.0, None),
        (-117.4258, 2.1, (1.48749, 70.41)),  # 10
        (37.996, 6.2, (1.84666, 23.78)),
        (287.5696, 4.2, None),
        (-53.8038, 3.3, (1.805181, 25.43)),
        (-38.973, 2.1, (1.816, 46.62)),
        (-2687.3318, d15, None),  # 15
        (-1365.0388, 3.8, (1.743997, 44.78)),
        (-93.5331, 0.1, None),
        (77.7004, 2.4, (1.84666, 23.78)),
        (47.761, 8.8, (1.603001, 65.46)),
        (-130.8829, d20, None),  # 20
        (-90.0052, 2.5, (1.84666, 23.78)),
        (-222.5672, d22, None),
        (156.581, 3.8, (1.49782, 82.52)),
        (-223.4996, 0.1, None),
        (48.3764, 4.0, (1.49782, 82.52)),  # 25
        (104.4479, 6.6, None),
        (INF, 15.4, None),  # 27: stop
        (629.9782, 3.8, (1.72825, 28.46)),
        (-55.448, 1.6, (1.57957, 53.71)),
        (55.4345, 4.0, None),  # 30
        (482.0258, 1.6, (1.8044, 39.57)),
        (58.8315, 4.0, None),
        (182.5454, 5.0, (1.49782, 82.52)),
        (-61.2108, 0.1, None),
        (40.0944, 6.5, (1.49782, 82.52)),  # 35
        (-880.4337, 4.75, None),
        (-53.2131, 2.0, (1.85026, 32.35)),
        (-148.8412, d38, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8416506B2/example-6")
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
