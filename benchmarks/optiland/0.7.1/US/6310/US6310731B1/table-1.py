"""US6310731B1/table-1: anamorphic cinema projection lens. Optiland 0.7.1.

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
X = "cylinder X"

ROWS = [  # radius, thickness, (index, Abbe number) at the e line, shape
    (-101.3, 4.0, (1.591, 61.0), X),
    (50.0, 7.7, (1.762, 27.2), X),
    (87.3, 71.3, None, X),
    (INF, 4.4, (1.711, 30.3), None),
    (122.4, 9.5, (1.716, 53.8), X),
    (-122.4, 2.0, None, X),
    (38.4, 6.0, (1.681, 54.9), None),
    (-783.3, 0.1, None, None),
    (35.9, 3.8, (1.758, 52.3), None),
    (55.5, 2.2, None, None),
    (-575.3, 9.2, (1.624, 36.4), None),
    (18.8, 6.1, None, None),  # stop
    (-18.5, 1.5, (1.704, 30.1), None),
    (70.7, 1.7, None, None),
    (99.6, 4.4, (1.792, 47.5), None),
    (-26.0, 0.3, None, None),
    (115.2, 3.9, (1.732, 54.7), None),
    (-53.2, 43.3, None, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6310731B1/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass, shape) in enumerate(ROWS, start=1):
    extra = {"radius": radius}
    if shape == X:  # flat in YZ, curved in XZ
        extra = {
            "surface_type": "toroidal",
            "radius": INF,
            "radius_y": INF,
            "radius_x": radius,
            "toroidal_coeffs_poly_y": [],
        }
    lens.surfaces.add(
        index=i,
        thickness=thickness,
        material=AbbeMaterialE(*glass) if glass else "air",
        is_stop=i == 12,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 60.6 / 2)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(E_LINE, is_primary=True)


def first_order(x, y):
    """Focal length and distance from the last surface to the focus."""
    rays = RealRays(x, y, -10.0, 0.0, 0.0, 1.0, 1.0, E_LINE)
    lens.surfaces.trace(rays)
    height, slope = (rays.x, rays.L) if x else (rays.y, rays.M)
    height, slope = value(height), value(slope) / value(rays.N)
    return -(x or y) / slope, ROWS[-1][1] - height / slope


f_y, bf_y = first_order(0.0, 0.01)
f_x, bf_x = first_order(0.01, 0.0)
print(json.dumps({"f_y": f_y, "f_x": f_x, "ratio": f_y / f_x, "bf_y": bf_y, "bf_x": bf_x}))
