"""US12831104B2/example-3: camera lens, 9 elements, 82.01 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 82.01 / 2.06
HALF_FIELD = 14.4845

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.5771, 5.35, (1.7725, 49.6)),  # 1
    (179.4303, 0.1, None),
    (40.3285, 4.836, (1.497, 81.61)),
    (129.0466, 0.1, None),
    (33.5684, 6.218, (1.456, 91.37)),  # 5
    (-229.0734, 1.0, (1.9004, 37.37)),
    (29.9047, 5.182, None),
    (INF, 1.066, None),  # 8: stop
    (88.7347, 1.0, (1.4875, 70.23)),
    (33.2383, 17.056, None),  # 10
    (40.9864, 8.072, (1.713, 53.87)),
    (-66.9077, 1.148, None),
    (159.0319, 1.157, (1.5814, 40.75)),
    (37.2505, 6.369, None),
    (46.6687, 2.874, (1.859, 22.73)),  # 15
    (78.4005, 7.093, None),
    (-26.554, 3.0, (1.9037, 31.31)),
    (-63.6154, 15.803, None),
    (INF, 1.6, (1.5168, 63.88)),
    (INF, 0.994062, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
