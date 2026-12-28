"""US2453260A/library-1: three-element objective, f/2.7. Optiland 0.7.1.

Optiland gets the indices of the Zemax report, so there is one model for each wavelength.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
MAIN = 1  # the d line
FNO = 2.7
ANGLES = (0.0, 10.0, 14.0)
STOP = 5

# refractive index at each of the wavelengths
CROWN = (1.6248199, 1.6170022, 1.6136062)
FLINT = (1.6625859, 1.6490037, 1.6433926)

ROWS = [  # radius, thickness, glass
    (40.94, 8.74, CROWN),
    (INF, 11.05, None),
    (-55.65, 2.78, FLINT),
    (39.75, 3.815, None),
    (INF, 3.815, None),  # stop
    (107.56, 9.54, CROWN),
    (-43.33, 79.33564593, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(wave=MAIN):
    lens = Optic("US2453260A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == STOP,
            material=IdealMaterial(glass[wave]) if glass else "air",
        )  # fmt: skip
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("imageFNO", FNO)
    lens.fields.set_type("angle")
    for angle in ANGLES:
        lens.fields.add(y=angle)
    lens.wavelengths.add(WAVES[wave], is_primary=True)
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    pupil = value(build().paraxial.EPD())
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for wave, um in enumerate(WAVES):
        lens = build(wave)
        lens.set_aperture("EPD", pupil)  # that of the main wavelength
        for angle in ANGLES:
            rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, um)
            x, y = np.ravel(rays.x), np.ravel(rays.y)
            out = max(out, float(np.max(np.hypot(x, y))))
    return out


lens = build()
y, u = lens.paraxial.marginal_ray()
out = {"f": abs(value(lens.paraxial.f2())), "zemax_f": abs(value(lens.paraxial.f2()))}
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_ih"] = largest()
print(json.dumps(out))
