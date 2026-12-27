"""US9172882B2/embodiment-6: zoom lens, 26 elements, 1 to 2.7 mm, f/2.91 to 4.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d14, d25, d34, d36, d42, d44
    1: (0.9999, 2.90603, 17.0123, 0.0409, 0.5736, 0.2382, 0.0782, 0.1594, 0.0138, 0.60341),
    2: (1.6429, 3.51911, None, 0.3278, 0.2867, 0.1374, 0.0834, 0.1542, 0.114, 0.603441),
    3: (2.6997, 4.15887, None, 0.5911, 0.0235, 0.0138, 0.2282, 0.0094, 0.2373, 0.603353),
}


def rows(d6, d14, d25, d34, d36, d42, d44):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (2.3217, 0.0971, (1.59349, 67)),  # 1
        (-9.2048, 0.0205, None),
        (0.9793, 0.0277, (1.90366, 31.3)),
        (0.7662, 0.0001, (1.56732, 42.8)),
        (0.7662, 0.1664, (1.437, 95.1)),  # 5
        (4.7902, d6, None),
        (5.5642, 0.0111, (1.8061, 40.7)),
        (1.4234, 0.0261, None),
        (2.6023, 0.0118, (1.90366, 31.3)),
        (0.4559, 0.0001, (1.56732, 42.8)),  # 10
        (0.4559, 0.0757, (1.94595, 18)),
        (0.9997, 0.1547, None),
        (-0.9748, 0.0166, (1.62041, 60.3)),
        (-15.5024, d14, None),
        (1.5519, 0.0504, (2.001, 29.1)),  # 15
        (-2.0366, 0.0028, None),
        (0.6108, 0.0334, (1.90366, 31.3)),
        (0.9065, 0.0518, None),
        (290.09, 0.0111, (1.94595, 18)),
        (1.0018, 0.0378, None),  # 20
        (INF, 0.057, None),  # 21: stop
        (-0.552, 0.0186, (1.80518, 25.5)),
        (-1.3903, 0.0001, (1.56732, 42.8)),
        (-1.3903, 0.0782, (1.8061, 33.3)),
        (-0.6651, d25, None),  # 25
        (10.6626, 0.0139, (2.00069, 25.5)),
        (0.6301, 0.0001, (1.56732, 42.8)),
        (0.6301, 0.0816, (1.59349, 67)),
        (-0.9552, 0.0028, None),
        (1.4628, 0.0413, (2.001, 29.1)),  # 30
        (-2.1582, 0.0255, None),
        (-1.5435, 0.0548, (1.94595, 18)),
        (-0.4536, 0.0111, (1.844, 24.8)),
        (1.5438, d34, None),
        (0.7032, 0.0555, (1.6502, 55.7)),  # 35
        (4.8856, d36, None),
        (1.8, 0.0111, (1.95375, 32.3)),
        (0.6799, 0.0411, None),
        (-22.4254, 0.052, (1.64, 60.2)),
        (-0.7481, 0.066, None),  # 40
        (-0.7075, 0.0111, (1.6, 42.5)),
        (1.5417, d42, None),
        (1.2195, 0.0541, (1.94595, 18)),
        (-4077.01, d44, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9172882B2/embodiment-6")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
