"""US4037934A/library-a: eight-element microscope objective, f/0.55. Optiland 0.7.1."""

import json

import numpy as np
from optiland import backend as be
from optiland.materials import BaseMaterial, Material
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 0.037, 0.0556)  # real image heights
BK7 = Material("N-BK7", "schott")

INDICES = {  # listed at the three wavelengths, by index and Abbe number
    (1.487, 84.5): (1.4909333, 1.4870012, 1.4851722),
    (1.618, 63.4): (1.6247543, 1.6180019, 1.6150105),
    (1.4339, 95.2): (1.4369864, 1.4339009, 1.4324304),
    (1.74, 28.3): (1.7585727, 1.7400051, 1.732435),
    (1.774, 49.4): (1.7849651, 1.7740031, 1.7693034),
}

ROWS = [  # radius, thickness, (index, Abbe number) or material
    (-7.543, 0.764, (1.487, 84.5)),  # stop
    (-1.212, 0.17373, (1.618, 63.4)),
    (-5.787, 0.069, None),
    (8.101, 0.933, (1.618, 63.4)),
    (-16.383, 0.78, None),
    (1.396, 1.077, (1.4339, 95.2)),
    (-1.755, 0.13878, (1.74, 28.3)),
    (-21.33, 0.15576, None),
    (1.164, 0.417, (1.4339, 95.2)),
    (5.722, 0.017, None),
    (0.591, 0.59, (1.774, 49.4)),
    (0.704, 0.09556608624, None),
    (INF, 0.06, BK7),
    (INF, 0.00002, None),
]


class Listed(BaseMaterial):
    """The indices listed in lens.md at the three wavelengths."""

    def __init__(self, *indices):
        super().__init__()
        self.indices = indices

    def _calculate_n(self, wavelength, **kwargs):
        return be.array(np.interp(be.to_numpy(wavelength), WAVES, self.indices))

    def _calculate_k(self, wavelength, **kwargs):
        return be.array(np.zeros_like(be.to_numpy(wavelength)))


def value(x):
    return float(np.ravel(x)[0])


def material(glass):
    if glass is None:
        return "air"
    return Listed(*INDICES[glass]) if isinstance(glass, tuple) else glass


def build(rows):
    lens = Optic("US4037934A/library-a")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material(glass),
            is_stop=i == 1,
        )  # fmt: skip
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("imageFNO", 0.55)
    lens.fields.set_type("real_image_height")
    for height in FIELDS:
        lens.fields.add(y=height)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in FIELDS:
        for wave in WAVES:
            rays = lens.trace_generic(0, height / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(ROWS)
lens.ray_tracer.set_aiming("robust")
y, u = lens.paraxial.marginal_ray()
f = value(lens.paraxial.f2())
# The patent counts from the specimen side, the end of this table: the front group I is
# components 1 to 3 (surfaces 6-12), the rear group II components 4 and 5 (surfaces 1-5).
f_i = value(build(ROWS[5:12]).paraxial.f2())
f_ii = value(build(ROWS[:5]).paraxial.f2())
out = {
    "f": f,
    "fii_fi": f_ii / f_i,
    "zemax_f": abs(f),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
