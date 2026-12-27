"""US4505553A/library-1: eleven-element microscope objective, f/0.6. Optiland 0.7.1."""

import json

import numpy as np
from optiland import backend as be
from optiland.materials import AbbeMaterial, BaseMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
FIELDS = (0, 0.06288, 0.12592)  # real image heights


class Listed(BaseMaterial):
    """The indices listed in lens.md at the three wavelengths."""

    def __init__(self, *indices):
        super().__init__()
        self.indices = indices

    def _calculate_n(self, wavelength, **kwargs):
        return be.array(np.interp(be.to_numpy(wavelength), WAVES, self.indices))

    def _calculate_k(self, wavelength, **kwargs):
        return be.array(np.zeros_like(be.to_numpy(wavelength)))


NBFD5 = Listed(1.7753428, 1.7620012, 1.7564173)
FDS9 = Listed(1.8720438, 1.8466577, 1.8365093)
LAK14 = Listed(1.7055126, 1.696803, 1.6929931)
CAF2 = Listed(1.4370251, 1.4338493, 1.432458)
KZFS4 = Listed(1.6231993, 1.6133999, 1.609196)
BK10 = Listed(1.5029566, 1.497821, 1.4955214)
SK14 = Listed(1.6100283, 1.6031104, 1.6000755)
F1 = AbbeMaterial(1.654, 39.6, model="buchdahl")
F2 = AbbeMaterial(1.617, 62.8, model="buchdahl")

ROWS = [  # radius, thickness, material
    (-3.779824, 0.77392, NBFD5),
    (3.362896, 1.88016, FDS9),
    (-30.476192, 2.50672, "air"),
    (70.50632, 0.752, LAK14),
    (4.4448, 4.3216, CAF2),
    (-4.44568, 0.84608, KZFS4),
    (-8.470096, 0.09408, "air"),
    (14.01296, 2.33216, CAF2),
    (-14.010512, 0.09408, "air"),
    (7.573968, 3.82608, CAF2),
    (-8.03616, 1.4344, F1),
    (4.722416, 3.44832, F2),
    (-12.27936, 0.09408, "air"),
    (4.167667821, 1.84112, BK10),
    (7.232624, 0.07344, "air"),  # stop
    (1.80132113, 1.99568, SK14),
    (1.624252731, 0.5841398463, "air"),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop):
    lens = Optic("US4505553A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, material) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material,
            is_stop=i == stop,
        )  # fmt: skip
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("imageFNO", 0.6)
    lens.fields.set_type("real_image_height")
    for height in FIELDS:
        lens.fields.add(y=height)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
    return lens


def largest():
    """Largest distance from the image center, over a polar grid on the whole pupil."""
    radius, turn = np.meshgrid(np.linspace(0, 1, 101), np.linspace(0, 2 * np.pi, 361))
    px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
    out = 0.0
    for height in FIELDS:
        for wave in WAVES:
            rays = lens.trace_generic(0, height / FIELDS[-1], px, py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(ROWS, 15)
# The element between surfaces 11 and 12, with air behind surface 12.
element = [ROWS[10], (ROWS[11][0], 1.0, "air")]
y, u = lens.paraxial.marginal_ray()
out = {
    "f56_surfaces_1_7": value(build(ROWS[:7], 1).paraxial.f2()),
    "f3n_surfaces_11_12": value(build(element, 1).paraxial.f2()),
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
