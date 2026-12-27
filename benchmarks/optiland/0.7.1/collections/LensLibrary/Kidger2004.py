"""LensLibrary/Kidger2004: nine-element microscope objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
ANGLES = (0.0, 1.4, 2.0)

FK51 = Material("FK51", "schott")
LLF1 = Material("LLF1", "schott")
SF5 = Material("SF5", "schott")
NKZFS4 = Material("N-KZFS4", "schott")
NSK11 = Material("N-SK11", "schott")
# not in the package: indices of lens.md
FK54 = DataMaterial.from_samples(WAVES, [1.4403373, 1.437, 1.4355194], name="FK54")

ROWS = [  # radius, thickness, material
    (INF, 1.3, "air"),
    (17.35664, 2.60396, FK51),
    (-21.74533, 0.2, "air"),
    (5.97609, 2.63782, LLF1),
    (3.06343, 1.83096, "air"),
    (-3.01507, 3.90374, SF5),
    (18.74531, 2.93552, FK51),
    (-5.87789, 0.2, "air"),
    (59.18729, 0.7, NKZFS4),
    (8.38842, 2.52456, FK54),
    (-17.32874, 0.2, "air"),  # stop
    (12.83435, 1.95758, FK54),
    (-30.45877, 0.2, "air"),
    (10.76567, 1.95157, FK51),
    (-26.59881, 0.2, "air"),
    (4.31068, 2.15003, NSK11),
    (6.00286, 3.806186108, "air"),
]

lens = Optic("LensLibrary/Kidger2004")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == 11
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 6.0)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
for w in WAVES:
    lens.wavelengths.add(w, is_primary=w == WAVES[1])


def value(x):
    return float(np.ravel(x)[0])


y, u = lens.paraxial.marginal_ray()
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    for w in WAVES:
        rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, w)
        ok = np.ravel(rays.i) > 0
        largest = max(largest, np.nanmax(np.hypot(rays.x, rays.y)[ok]))

print(json.dumps({
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": float(largest),
}))
