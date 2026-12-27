"""US6310731B1/table-3: anamorphic cinema projection lens. Optiland 0.7.1.

The paraxial tools of Optiland only see the YZ plane, so both directions are taken from real
rays 0.01 mm from the axis.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic
from optiland.rays import RealRays

INF = np.inf
E_LINE = 0.5460740

ROWS = [  # radius in YZ, radius in XZ, thickness, (index, Abbe number) at the e line
    (INF, -151.9, 4.8, (1.623, 60.1)),
    (INF, 40.0, 13.0, (1.624, 36.1)),
    (INF, 137.5, 86.2, None),
    (INF, INF, 4.5, (1.624, 36.1)),
    (INF, 101.3, 11.2, (1.623, 60.1)),
    (INF, -137.5, 2.0, None),
    (68.5, 68.5, 9.0, (1.643, 59.9)),
    (-690.3, -690.3, 0.1, None),
    (54.8, 54.8, 5.6, (1.758, 52.1)),
    (117.0, 117.0, 4.0, None),
    (-1869.5, -1869.5, 13.2, (1.652, 33.6)),
    (33.4, 33.4, 8.9, None),  # stop
    (-36.2, -36.2, 1.9, (1.652, 33.6)),
    (198.4, 198.4, 5.2, None),
    (1488.1, 1488.1, 6.4, (1.758, 52.1)),
    (-49.7, -49.7, 0.4, None),
    (124.8, 124.8, 5.8, (1.622, 63.2)),
    (-81.6, -81.6, 17.7, None),
    (-151.9, INF, 4.0, (1.652, 33.6)),
    (-122.0, INF, 23.8, None),
    (-89.9, INF, 2.9, (1.489, 70.2)),
    (300.2, INF, 17.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6310731B1/table-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (ry, rx, thickness, glass) in enumerate(ROWS, start=1):
    extra = {"radius": ry}
    if rx != ry:
        extra = {"surface_type": "toroidal", "radius": ry, "radius_y": ry, "radius_x": rx}
    lens.surfaces.add(
        index=i,
        thickness=thickness,
        material=AbbeMaterialE(*glass) if glass else "air",
        is_stop=i == 12,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 49.55)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(E_LINE, is_primary=True)


def focal_length(x, y):
    """From a parallel ray close to the axis."""
    rays = RealRays(x, y, -10.0, 0.0, 0.0, 1.0, 1.0, E_LINE)
    lens.surfaces.trace(rays)
    slope = value(rays.L if x else rays.M) / value(rays.N)
    return -(x or y) / slope


f_y = focal_length(0.0, 0.01)
f_x = focal_length(0.01, 0.0)
print(json.dumps({"f_y": f_y, "f_x": f_x, "anamorphic_factor": f_y / f_x}))
