"""US12791833B2/example-6: camera lens, 11 elements, 6.26 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.26 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.8573, 0.9998, (1.84666, 23.78)),  # 1
    (5.1869, 0.8581, None),
    (10.1943, 0.9998, (1.83481, 42.74)),
    (5.0234, 1.179, None),
    (-40.633, 1.0102, (1.497, 81.54)),  # 5
    (5.3251, 3.3578, (1.8919, 37.13)),
    (-14.6356, 0.0998, None),
    (20.0768, 0.9999, (1.69895, 30.13)),
    (3.6793, 0.3038, None),
    (8.2921, 1.9191, (1.89286, 20.36)),  # 10
    (29.9238, 1.0869, None),
    (INF, 0.4998, None),  # 12: stop
    (20.5518, 2.8535, (1.804, 46.53)),
    (-6.1019, 1.4645, None),
    (-38.2796, 0.9998, (1.85896, 22.73)),  # 15
    (7.4766, 0.7632, None),
    (11.067, 5.4626, (1.497, 81.54)),
    (-4.375, 0.7501, (1.89286, 20.36)),
    (-7.8773, 0.4586, None),
    (23.6538, 2.4553, (1.95906, 17.47)),  # 20
    (-47.7742, 1.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 3.8711, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791833B2/example-6")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
