"""LensLibrary/Smith1998b: Tessar camera lens, f/3.5. Optiland 0.7.1.

Optiland gets the indices of the Zemax report, so there is one model for each wavelength.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
MAIN = 1  # the d line
FNO = 3.5
ANGLES = (0.0, 11.3, 22.6)
STOP = 6

# refractive index at each of the wavelengths
LAFN21 = (1.7999198, 1.7883089, 1.7833135)
SF15 = (1.7154602, 1.6989513, 1.6922146)
F5 = (1.6146123, 1.6034203, 1.5987453)

ROWS = [  # radius, thickness, glass
    (INF, 4.0, None),
    (22.5851, 3.5, LAFN21),
    (3174.661, 4.005808, None),
    (-39.77737, 1.5, SF15),
    (20.74764, 2.0, None),
    (INF, 4.06086, None),  # stop
    (-502.9552, 1.5, F5),
    (47.47455, 3.5, LAFN21),
    (-28.85977, 42.58433, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(wave=MAIN):
    lens = Optic("LensLibrary/Smith1998b")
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
out = {"zemax_f": abs(value(lens.paraxial.f2()))}
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_ih"] = largest()
print(json.dumps(out))
