"""US3942876A/table-4: telephoto lens, 6 elements, 200 mm, f/3.0. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.828, 12, (1.56873, 63.1)),
    (3586.0, 0.5, None),
    (62.384, 11.3, (1.5168, 64.2)),
    (428.03, 5.46, None),
    (-254.83, 4.13, (1.80518, 25.5)),
    (64.06, 14.605, None),
    (INF, 14.605, None),  # stop
    (-1567.0, 5.61, (1.80518, 25.5)),
    (-54.7, 5.24, None),
    (-38.14, 1.85, (1.7127, 43.3)),
    (-157.93, None, None),  # 11: changes when focusing
    (71.98, 2, (1.57957, 53.7)),
    (47.56, None, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, object_distance=INF):
    lens = Optic("US3942876A/table-4")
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


def focused(focus_space, image_distance, object_distance=INF):
    rows = list(ROWS)
    rows[10] = (rows[10][0], focus_space, None)
    rows[12] = (rows[12][0], image_distance, None)
    return build(rows, STOP, object_distance)


lens = focused(3.2, 77.5)
lens.set_aperture("EPD", 200 / 3.0)
lens.fields.set_type("angle")
lens.fields.add(y=0)
y, u = lens.paraxial.marginal_ray()
out = {"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}

corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1)
corrector.set_aperture("EPD", 1.0)
corrector.fields.set_type("angle")
corrector.fields.add(y=0)
out["f_corrector"] = value(corrector.paraxial.f2())

# The position of the video
lens = focused(13.9336, 64.1, 2372.0)
lens.set_aperture("float_by_stop_size", 2 * 18.3)
lens.fields.set_type("object_height")
lens.fields.add(y=0)
lens.fields.add(y=258.072)
out["f_video"] = value(lens.paraxial.f2())
out["epd_video"] = value(lens.paraxial.EPD())

# Optiland gives the coefficients with the opposite sign. The object point is above the axis, so the
# image height is negative. That turns the sign of S2 and S5 once more.
SIGNS = (-1, 1, -1, -1, 1)
table = np.asarray(lens.aberrations.seidels_per_surface(), dtype=float)
sums = np.asarray(lens.aberrations.seidels(), dtype=float)
for i in range(1, len(ROWS) + 1):
    if i != STOP:
        for k, sign in enumerate(SIGNS):
            out[f"S{k + 1}_{i}"] = sign * table[k, i - 1]
for k, sign in enumerate(SIGNS):
    out[f"S{k + 1}_sum"] = sign * sums[k]

opd = OPD(lens, (0, 0), WAVELENGTH, distribution="uniform", num_rays=65)
waves = np.ravel(np.asarray(opd.get_data((0, 0), WAVELENGTH).opd, dtype=float))
out["wavefront_pv"] = float(np.ptp(waves))
out["wavefront_rms"] = float(waves.std())
print(json.dumps(out))
