"""US8049968B2/embodiment-5: zoom lens, 18 elements, 70.723 to 388.139 mm, f/4.05 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d5, d10, d17, d20, d26, d31
    1: (70.7231, 4.05, 2.5, 51.3031, 18.8055, 1.4049, 18.9608, 62.011),
    2: (167.0889, 5.32, 49.123, 21.4622, 10.7526, 7.7484, 15.5224, 93.889),
    3: (388.1393, 5.87, 100.5475, 2, 0.9318, 12.6161, 4.1107, 119.825),
}


def rows(d5, d10, d17, d20, d26, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (341.4865, 2.3, (1.8042, 46.5)),  # 1
        (100.0749, 8.6788, (1.497, 81.61)),
        (-580.6182, 0.3, None),
        (102.6378, 7.9544, (1.497, 81.61)),
        (-1349.2717, d5, None),  # 5
        (250, 1.7, (1.63854, 55.45)),
        (38.5099, 5.5546, None),
        (-113.582, 1.3, (1.48749, 70.44)),
        (50.7413, 3.1884, (1.8061, 33.27)),
        (154.1035, d10, None),  # 10
        (83.8353, 3.7221, (1.63854, 55.45)),
        (-166.1224, 1.8375, None),
        (-44.9779, 1.3078, (1.83481, 42.72)),
        (232.9722, 0.2, None),
        (59.8407, 3.972, (1.84666, 23.78)),  # 15
        (-354.681, 2.0, None),
        (INF, d17, None),  # 17: stop
        (204.1703, 1.3, (1.84666, 23.78)),
        (34.6621, 6.4963, (1.64769, 33.84)),
        (-98.0309, d20, None),  # 20
        (-317.9391, 1.3, (1.84666, 23.78)),
        (36.5447, 10.8707, (1.63854, 55.45)),
        (-25.8401, 1.3, (1.8061, 33.27)),
        (-60.561, 0.2, None),
        (59.5597, 4.6131, (1.84666, 23.78)),  # 25
        (-533.7403, d26, None),
        (63.6049, 1.2, (1.72, 50.34)),
        (31.8746, 3.6172, None),
        (-235.1399, 4.0756, (1.78472, 25.72)),
        (-37.4552, 1.2, (1.8042, 46.5)),  # 30
        (237.3893, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8049968B2/embodiment-5")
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
