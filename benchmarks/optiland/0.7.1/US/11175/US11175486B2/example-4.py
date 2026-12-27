"""US11175486B2/example-4: zoom lens, 30 elements, 20.851 to 938.315 mm, f/4.08 to 9.81. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d6, d15, d22
    1: (20.851, 4.08, 3.203, 203.336, 2.931),
    2: (469.574, 6.92, 131.172, 32.164, 46.134),
    3: (938.315, 9.81, 139.942, 3.305, 66.224),
}


def rows(d6, d15, d22):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (156.18317, 5.142, (1.56883, 56.36)),  # 1
        (109.71762, 22.447, (1.497, 81.61)),
        (-348.50988, 1.099, None),
        (141.75177, 15.929, (1.497, 81.61)),
        (-260.97976, 3.5, (1.77231, 47.26)),  # 5
        (249.38348, d6, None),
        (62.27432, 5.626, (1.8044, 39.58)),
        (219.65214, 4.696, None),
        (124.64918, 1.902, (1.91082, 35.25)),
        (32.78579, 4.144, None),  # 10
        (-39.23641, 1.77, (1.72916, 54.68)),
        (-621.5578, 0.981, None),
        (-74.95867, 5.22, (1.79973, 27.23)),
        (-19.22124, 4.583, (1.713, 53.87)),
        (319.92408, d15, None),  # 15
        (122.02579, 3.057, (1.497, 81.61)),
        (-154.14098, 0.1, None),
        (64.33922, 5.659, (1.497, 81.61)),
        (-544.93838, 1.112, None),
        (58.5117, 1.35, (1.91082, 35.25)),  # 20
        (28.83566, 8.746, (1.53775, 74.7)),
        (-2000.43146, d22, None),
        (INF, 2.0, None),  # 23: stop
        (388.94584, 4.978, (1.72342, 37.95)),
        (-58.53854, 0.975, None),  # 25
        (-30.3885, 2.437, (1.8044, 39.58)),
        (86.84352, 1.647, None),
        (98.18704, 6.467, (1.51742, 52.43)),
        (-25.28694, 2.0, None),
        (-120.65758, 1.561, (1.713, 53.87)),  # 30
        (59.11034, 0.973, None),
        (-128.62294, 0.6, (1.713, 53.87)),
        (94.42399, 0.16, None),
        (18.73693, 3.624, (1.8, 29.84)),
        (41.87423, 2.272, None),  # 35
        (263.92579, 1.255, (1.6485, 53.02)),
        (18.0594, 3.743, None),
        (43.96796, 3.337, (1.65412, 39.68)),
        (-43.98322, 0.1, None),
        (22.01729, 4.722, (1.51742, 52.43)),  # 40
        (-30.3733, 1.0, (1.85478, 24.8)),
        (271.87625, 5.243, None),
        (-41.64059, 0.95, (1.7725, 49.6)),
        (17.03034, 2.447, (1.6398, 34.47)),
        (44.02818, 1.018, None),  # 45
        (-52.57979, 0.988, (1.713, 53.87)),
        (40.14766, 1.815, None),
        (37.30676, 4.618, (1.51742, 52.43)),
        (-19.50296, 22.874, None),
        (42.6067, 1.958, (1.80518, 25.42)),  # 50
        (146.55832, 0.95, None),
        (106.1615, 3.731, (1.51742, 52.43)),
        (-22.51247, 1.027, (1.85478, 24.8)),
        (-337.93548, 10.364, None),
        (INF, 1.0, (1.5168, 64.2)),  # 55
        (INF, 0.895, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11175486B2/example-4")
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
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
print(json.dumps(out))
