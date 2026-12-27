"""US8947789B2/example-4: camera lens, 6 elements, 1.162 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.162 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.715, 0.4, (1.882998, 40.8)),  # 1
    (0.716, 0.3, None),
    (5.088, 1.1, (1.595509, 39.24)),
    (-1.25, 0.35, (1.806098, 40.92)),
    (INF, 0.0, None),  # 5
    (0.4, 0.035, None),  # 6: stop
    (INF, 0.97, (1.620408, 60.3)),
    (-1.384, 0.1, None),
    (3.521, 1.15, (1.729157, 54.68)),
    (-1.25, 0.4, (1.92286, 18.9)),  # 10
    (-3.953, 0.43, None),
    (INF, 3.5, (1.559196, 53.9)),
    (INF, 0.3, (1.516329, 64.1)),
    (INF, -0.128122, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8947789B2/example-4")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
