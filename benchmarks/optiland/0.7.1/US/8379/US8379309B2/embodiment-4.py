"""US8379309B2/embodiment-4: zoom lens, 17 elements, 102.721 to 290.307 mm, f/4.11 to 5.77.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d19, d24, d30
    1: (102.7209, 4.11397, 5.9655, 33.6396, 7.4452, 12.4788, 2.8724, 15.418256),
    2: (174.191, 4.86257, 3.5449, 57.5749, 7.493, 6.156, 1.8996, 27.889131),
    3: (290.307, 5.77082, 2.1271, 83.6685, 2.3486, 1.0408, 1.0732, 42.069792),
}


def rows(d5, d8, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (120.5144, 4.1018, (1.48749, 70.4)),  # 1
        (INF, 0.2001, None),
        (85.6357, 1.9007, (1.68893, 31.2)),
        (54.1216, 6.4013, (1.497, 81.6)),
        (300.4957, d5, None),  # 5
        (35.2685, 0.9001, (1.62004, 36.3)),
        (21.4721, 4.2033, (1.48749, 70.4)),
        (INF, d8, None),
        (-78.3684, 0.8007, (1.7725, 49.6)),
        (29.033, 1.3111, None),  # 10
        (34.4949, 2.3012, (1.94595, 18)),
        (-162.9594, 0.8006, (1.90366, 31.3)),
        (30.0401, 4.2635, None),
        (INF, 17.1927, None),  # 14: stop
        (51.3922, 2.5001, (1.58913, 61.3)),  # 15
        (-73.3439, 0.1501, None),
        (26.7508, 0.8, (1.84666, 23.8)),
        (14.9886, 5.0238, (1.58913, 61.3)),
        (-87.4347, d19, None),
        (23.2317, 0.8004, (1.7725, 49.6)),  # 20
        (13.1034, 2.0804, None),
        (-50.373, 2.051, (1.84666, 23.8)),
        (-17.7424, 0.8004, (1.7725, 49.6)),
        (32.7327, d24, None),
        (22.4145, 5.1011, (1.5168, 64.2)),  # 25
        (-22.4519, 3.6923, None),
        (-18.2083, 0.8007, (1.91082, 35.2)),
        (-312.6198, 0.15, None),
        (43.5206, 2.3008, (1.84666, 23.8)),
        (-637.0691, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379309B2/embodiment-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
