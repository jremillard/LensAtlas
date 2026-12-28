"""LensLibrary/Yu2024: long-working-distance air objective for two-photon microscopy. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.8, 1.05, 1.3)
HEIGHTS = (0.0, 3.0, -3.0)

LAH58 = Material("S-LAH58", "ohara")
LAH59 = Material("S-LAH59", "ohara")
FPM2 = Material("S-FPM2", "ohara")
NPH3 = Material("S-NPH3", "ohara")
BK7 = Material("N-BK7", "schott")
# not in the package: indices of lens.md
LAL21 = DataMaterial.from_samples(WAVES, [1.6934011, 1.6878143, 1.6840029], name="S-LAL21")
SEAWATER = DataMaterial.from_samples(WAVES, [1.3349003, 1.3309927, 1.3269503], name="SEAWATER")

ROWS = [  # radius, thickness, material
    (INF, -1.0, "air"),  # stop
    (-14.773, 13.669, LAH58),
    (1572.581, 12.899, LAL21),
    (-26.775, 1.692, "air"),
    (240.655, 7.464, LAH59),
    (-60.321, 5.621, "air"),
    (47.162, 10.302, FPM2),
    (-41.597, 1.999, NPH3),
    (84.414, 0.5, "air"),
    (22.719, 8.777, LAH58),
    (45.328, 2.194, "air"),
    (INF, 20.006, "air"),
    (INF, 0.17, BK7),
    (INF, 0.35, SEAWATER),
]

lens = Optic("LensLibrary/Yu2024")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 1
    )
lens.surfaces.add(index=len(ROWS) + 1, material=SEAWATER)  # the image lies in sea water
lens.set_aperture("EPD", 20.0)
lens.fields.set_type("paraxial_image_height")
for height in HEIGHTS:
    lens.fields.add(y=height)
for w in WAVES:
    lens.wavelengths.add(w, is_primary=w == WAVES[0])


def value(x):
    return float(np.ravel(x)[0])


focal = abs(value(lens.paraxial.f2()))
n_image = value(SEAWATER.n(WAVES[0]))
edge = lens.trace_generic(0, 0, 0, 1, WAVES[0])
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for height in HEIGHTS:
    for w in WAVES:
        rays = lens.trace_generic(0, height / 3.0, px, py, w)
        ok = np.ravel(rays.i) > 0
        largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "f_air": focal / n_image,
    "na": n_image * float(np.hypot(value(edge.L), value(edge.M))),
    "zemax_f": focal,
    "zemax_ih": float(largest),
}))
