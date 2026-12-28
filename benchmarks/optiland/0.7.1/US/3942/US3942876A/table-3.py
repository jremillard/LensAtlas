"""US3942876A/table-3: telephoto lens, 6 elements, 135 mm, f/2.3. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.237, 12.918, (1.623, 56.9)),
    (759.41, 3.977, None),
    (40.464, 8.653, (1.498, 65.1)),
    (103.15, 3.806, None),
    (-317.56, 4, (1.805, 25.5)),
    (36.719, 11.7335, None),
    (INF, 11.7335, None),  # stop
    (101.995, 6.936, (1.699, 30.1)),
    (-64.646, 15.544, None),
    (-41.418, 2.8, (1.806, 40.7)),
    (-645.29, None, None),  # 11: changes when focusing
    (-187.767, 3.4, (1.596, 39.2)),
    (-96.478, 40.485, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, object_distance=INF):
    lens = Optic("US3942876A/table-3")
    lens.surfaces.add(index=0, thickness=object_distance)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focused(focus_space):
    rows = list(ROWS)
    rows[10] = (rows[10][0], focus_space, None)
    return build(rows, STOP)


lens = focused(1)
lens.set_aperture("EPD", 135 / 2.3)
lens.fields.set_type("angle")
lens.fields.add(y=0)
y, u = lens.paraxial.marginal_ray()
out = {"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}

corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1)
corrector.set_aperture("EPD", 1.0)
corrector.fields.set_type("angle")
corrector.fields.add(y=0)
out["f_corrector"] = value(corrector.paraxial.f2())
print(json.dumps(out))
