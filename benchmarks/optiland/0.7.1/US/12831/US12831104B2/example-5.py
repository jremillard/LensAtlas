"""US12831104B2/example-5: camera lens, 14 elements, 68.369 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 68.369 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (113.3605, 3.581, (1.9229, 18.9)),  # 1
    (259.4789, 2.0, None),
    (64.8154, 7.756, (1.7495, 35.28)),
    (-305.8877, 1.0, (1.9229, 18.9)),
    (89.4171, 9.65, None),  # 5
    (42.6939, 1.0, (1.9037, 31.34)),
    (24.8498, 8.072, (1.6584, 50.88)),
    (195.3643, 2.647, None),
    (INF, 2.021, None),  # 9: stop
    (-123.7398, 2.263, (1.859, 22.73)),  # 10
    (-60.4222, 1.0, (1.5225, 59.84)),
    (34.0422, 20.093, None),
    (35.0724, 8.638, (1.6584, 50.88)),
    (-72.0999, 0.816, None),
    (-53.1994, 6.085, (2.0033, 28.27)),  # 15
    (-57.0661, 1.418, None),
    (200.0, 4.047, (1.5503, 75.5)),
    (-70.0, 1.0, (1.7888, 28.43)),
    (88.7178, 5.496, None),
    (146.9186, 1.0, (1.7847, 26.29)),  # 20
    (35.2338, 8.408, (2.001, 29.14)),
    (-294.1634, 5.492, None),
    (-25.418, 1.0, (1.6889, 31.07)),
    (-199.9991, 9.0, None),
    (INF, 1.6, (1.5168, 63.88)),  # 25
    (INF, 1.009549, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12831104B2/example-5")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
