"""US2050024A/library-1: microscope objective with an ideal lens behind it. Optiland 0.7.1.

The ideal lens is Optiland's paraxial surface.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
HEIGHTS = (0, 0.1, 0.15)  # object heights
STOP = 15

CROWN = (1.52, 64)
FLINT = (1.74, 28)
LENS_V = (1.62, 64)

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2, CROWN),
    (-2.513, 0.1, None),
    (INF, 1.6, CROWN),
    (-4.196, 0.1, None),
    (INF, 0.5, FLINT),
    (4.196, 2.5, CROWN),
    (-5.797, 0.5, None),
    (13.15243876, 2.2, LENS_V),
    (-39.34, 3.4, None),
    (-4.01, 0.5, FLINT),
    (6.619, 4.5, None),
    (-489, 1.4, CROWN),
    (-11.7, 0, None),
    (-489, 1.4, CROWN),
    (-11.7, 2, None),  # stop
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US2050024A/library-1")
lens.surfaces.add(index=0, thickness=1.2)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == STOP,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
    )  # fmt: skip
lens.surfaces.add(index=16, surface_type="paraxial", f=10.0, thickness=10)
lens.surfaces.add(index=17)
lens.set_aperture("objectNA", 0.4)
lens.fields.set_type("object_height")
for height in HEIGHTS:
    lens.fields.add(y=height)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])

px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for height in HEIGHTS:
    for wave in WAVES:
        rays = lens.trace_generic(0, height / HEIGHTS[-1], px, py, wave)
        largest = max(largest, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))

print(
    json.dumps(
        {
            "zemax_f": abs(value(lens.paraxial.f2())),
            "zemax_mag": abs(value(lens.paraxial.magnification())),
            "zemax_ih": float(largest),
        }
    )
)
