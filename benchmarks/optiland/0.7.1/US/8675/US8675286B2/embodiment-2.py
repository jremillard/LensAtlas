"""US8675286B2/embodiment-2: zoom lens, 18 elements, 103.003 to 290.988 mm, f/4.1 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d22, d33
    1: (103.0032, 4.1004, 5.9794, 4.2172, 19.5937, 14.1268, 18.6868, 20.950772),
    2: (173.1303, 5.20054, 3.5002, 49.3425, 8.3597, 10.8964, 11.1025, 20.936252),
    3: (290.9878, 5.77035, 2.0995, 64.6431, 3.5293, 11.5107, 1.4924, 45.280283),
}


def rows(d5, d8, d13, d22, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (120.1286, 5.0, (1.48749, 70.4)),  # 1
        (-426.7603, 0.2, None),
        (80.1441, 1.3353, (1.64769, 33.8)),
        (45.7348, 7.0, (1.497, 81.6)),
        (278.2226, d5, None),  # 5
        (51.862, 0.8638, (1.69351, 53.4)),
        (36.7247, 3.3874, (1.5168, 64.2)),
        (99.9457, d8, None),
        (-196.844, 0.8, (1.7552, 27.5)),
        (18.506, 2.6412, (1.94595, 18)),  # 10
        (74.9375, 0.5043, None),
        (-410.341, 0.8, (1.90366, 31.3)),
        (46.0027, d13, None),
        (INF, 18.2132, None),  # 14: stop
        (40.5576, 2.6404, (1.497, 81.6)),  # 15
        (-143.7451, 1.0597, None),
        (212.1943, 0.8, (1.74, 28.2)),
        (29.2762, 1.8517, None),
        (57.9986, 2.7167, (1.5168, 64.2)),
        (-57.287, 0.2, None),  # 20
        (24.0747, 2.9449, (1.52542, 64.6)),
        (403.4475, d22, None),
        (177.9198, 0.8109, (1.91082, 35.2)),
        (22.2405, 1.735, None),
        (-53.5141, 2.5777, (1.80518, 25.5)),  # 25
        (-13.2956, 0.8, (1.7433, 49.2)),
        (95.4847, 1.4799, None),
        (33.0354, 3.936, (1.48749, 70.4)),
        (-22.2806, 5.2895, None),
        (-18.6674, 0.8, (1.91082, 35.2)),  # 30
        (-47.7642, 0.2, None),
        (123.8585, 1.8491, (1.84666, 23.8)),
        (-110.386, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8675286B2/embodiment-2")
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
