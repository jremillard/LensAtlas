"""US7821720B2/library-b: very wide endoscope objective, f/1.37. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618  # for the values of the patent
ZEMAX = 0.55  # for the values of the Zemax file, which has other indices
FIELDS = (0, 25, 50, 85)
STOP = 4
VIGNETTING = [  # field angle, VDY, VCY; the pupil is centered in x, so VCX plays no part
    (0, 0, 0),
    (25, -0.00737256, 0.00737264),
    (50, -0.207492, 0.207513),
    (85, -0.402433, 0.402473),
]

ROWS = [  # radius, thickness, (index, Abbe number), index of the Zemax file at 0.55 um
    (12.55, 0.25, None, None),
    (12.3, 0.323, (1.530894, 66.18), 1.5312803),
    (0.8228, 1.396, None, None),
    (INF, 0.3, None, None),  # stop
    (-3.61427, 0.734, (1.62041, 60.32), 1.6232119),
    (-1.68472, 0.1, None, None),
    (16.54421, 0.733, (1.542767, 65.22), 1.5435195),
    (-3.37801, 0.1, None, None),
    (2.74422, 1.403, (1.729373, 46.04), 1.7331458),
    (-1.35, 0.45, (1.755201, 27.58), 1.7629203),
    (-42.46217, 0.098, None, None),
    (INF, 1.5, (1.4585, 67.8), 1.4599516),
    (INF, 0.138, None, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(first=1, last=13, stop=STOP, wave=D):
    lens = Optic("US7821720B2/library-b")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass, zemax = ROWS[number - 1]
        if glass is None:
            material = "air"
        elif wave == ZEMAX:
            material = IdealMaterial(zemax)
        else:
            material = AbbeMaterial(*glass, model="buchdahl")
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=number == stop, material=material
        )
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", 0.7)
    lens.fields.set_type("angle")
    for angle in FIELDS:
        lens.fields.add(y=angle)
    lens.wavelengths.add(wave, is_primary=True)
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle, vdy, vcy in VIGNETTING:
        py = vdy + np.array([1.0, -1.0]) * (1 - vcy)
        rays = lens.trace_generic(0, angle / FIELDS[-1], np.zeros(2), py, ZEMAX)
        out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(wave=ZEMAX)
lens.ray_tracer.set_aiming("robust")
y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(build().paraxial.f2()),
    "f_2_3": value(build(2, 3, stop=2).paraxial.f2()),
    "f_5_13": value(build(5, 13, stop=5).paraxial.f2()),
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
