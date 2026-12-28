"""US1792917A/library-1: symmetrical photographic lens by Merte, f/4.5. Optiland 0.7.1."""

import json

import numpy as np
from optiland import backend as be
from optiland.materials import AbbeMaterial, BaseMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
STOP = 6
FIELDS = [  # field angle, VDY, VCY; the pupil is centered in x, so VCX plays no part
    (0, 0, 0),
    (21, 0.0212309, 0.262125),
    (32.5, -0.00934266, 0.561997),
]

ROWS = [  # radius, thickness, (index, Abbe number), indices of the Zemax file at WAVES
    (25.9, 5.12, (1.61087, 55.8), (1.6184968, 1.6108722, 1.6075537)),
    (-96.1, 2.31, (1.53994, 47.4), (1.5479841, 1.5400022, 1.5365963)),
    (18.41, 0.75, None, None),
    (23.78, 3.48, (1.56064, 61.1), (1.5673726, 1.5610018, 1.5581945)),
    (35.54, 2.9, None, None),
    (INF, 2.8, None, None),  # stop
    (-33.12, 3.96, (1.56064, 61.1), (1.5663612, 1.5600018, 1.5571995)),
    (-22.74, 1.57, None, None),
    (-18.14, 1.88, (1.53994, 47.4), (1.5479841, 1.5400022, 1.5365963)),
    (77.38, 5.56, (1.61087, 55.8), (1.6184968, 1.6108722, 1.6075537)),
    (-25.37, 86.82209917, None, None),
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


def build(zemax):
    """The lens of the patent, or with the rounded glasses of the Zemax file."""
    lens = Optic("US1792917A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass, listed) in enumerate(ROWS, start=1):
        if glass is None:
            material = "air"
        else:
            material = Listed(*listed) if zemax else AbbeMaterial(*glass, model="buchdahl")
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == STOP
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("imageFNO", 4.5)
    lens.fields.set_type("angle")
    for angle, _, _ in FIELDS:
        lens.fields.add(y=angle)
    for wave in WAVES:
        lens.wavelengths.add(wave, is_primary=wave == WAVES[1])
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    out = 0.0
    for angle, vdy, vcy in FIELDS:
        py = vdy + np.array([1.0, -1.0]) * (1 - vcy)
        for wave in WAVES:
            rays = lens.trace_generic(0, angle / FIELDS[-1][0], np.zeros(2), py, wave)
            out = max(out, np.nanmax(np.hypot(np.ravel(rays.x), np.ravel(rays.y))))
    return float(out)


lens = build(zemax=True)
lens.ray_tracer.set_aiming("robust")
y, u = lens.paraxial.marginal_ray()
out = {
    "f": value(build(zemax=False).paraxial.f2()),
    "zemax_f": abs(value(lens.paraxial.f2())),
    "zemax_bf": -value(y[-2]) / value(u[-2]),
    "zemax_ih": largest(),
}
print(json.dumps(out))
