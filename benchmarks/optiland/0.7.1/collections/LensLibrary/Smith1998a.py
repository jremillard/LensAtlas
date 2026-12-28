"""LensLibrary/Smith1998a: Cooke triplet, f = 52, f/3.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import DataMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
ANGLES = (0.0, 11.3, 22.6)
STOP = 6
LAFN21 = DataMaterial.from_samples(WAVES, [1.7999198, 1.7883089, 1.7833135], name="LAFN21")
SF53 = DataMaterial.from_samples(WAVES, [1.7463473, 1.7283009, 1.7209592], name="SF53")

ROWS = [  # radius, thickness, material
    (INF, 4, "air"),
    (21.74267, 3.5, LAFN21),
    (400.8834, 4.321867, "air"),
    (-43.54159, 1.5, SF53),
    (20.87459, 2, "air"),
    (INF, 4.854339, "air"),  # stop
    (165.5048, 3, LAFN21),
    (-30.5771, 41.57679, "air"),
    (INF, 0, "air"),
]

lens = Optic("LensLibrary/Smith1998a")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material, is_stop=i == STOP
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("imageFNO", 3.5)
lens.fields.set_type("angle")
for angle in ANGLES:
    lens.fields.add(y=angle)
for wave in WAVES:
    lens.wavelengths.add(wave, is_primary=wave == WAVES[1])

# The rays fill the paraxial entrance pupil.
px, py = np.zeros(2), np.array([1.0, -1.0])  # top and bottom edge rays
largest = 0.0
for angle in ANGLES:
    for wave in WAVES:
        rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, wave)
        largest = max(largest, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))

focal = abs(float(np.ravel(lens.paraxial.f2())[0]))
print(json.dumps({"zemax_f": focal, "zemax_ih": float(largest)}))
