"""US3942876A/table-1: telephoto lens, 7 elements, 300 mm, f/4.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

ROWS = [  # radius, thickness, (index, Abbe number)
    (86.177, 10, (1.498, 66.7)),
    (-4025.35, 0.3, None),
    (68.91, 13.3, (1.533, 45.9)),
    (-177.8, 0, None),
    (-177.8, 6, (1.613, 43.8)),
    (INF, 1.81, None),
    (3140.932, 6, (1.847, 23.8)),
    (83.236, 29.136, None),
    (INF, 29.136, None),  # stop
    (-322.731, 5.794, (1.785, 25.6)),
    (-52.222, 3.796, None),
    (-40.0201, 6.28, (1.816, 44.5)),
    (-419.537, None, None),  # 13: changes when focusing
    (132.6794, 3.828, (1.516, 64.0)),
    (76.992, 93.39, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, object_distance=INF):
    lens = Optic("US3942876A/table-1")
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
    rows[12] = (rows[12][0], focus_space, None)
    return build(rows, STOP)


lens = focused(1.22)
lens.set_aperture("EPD", 300 / 4.5)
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
