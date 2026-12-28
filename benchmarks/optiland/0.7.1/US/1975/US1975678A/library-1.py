"""US1975678A/library-1: fast Sonnar-type camera lens, f/1.5. Optiland 0.7.1.

Optiland gets the indices of the Zemax report, so there is one model for each wavelength.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVES = (0.4861327, 0.5875618, 0.6562725)
MAIN = 1  # the d line
FNO = 1.5
ANGLES = (0.0, 14.0, 21.0)
STOP = 7
VDY = (0.0, 0.1798849, 0.3792669)  # vignetting factors of the Zemax file, one for each angle
VCY = (0.0, 0.1799039, 0.3793056)

# refractive index at each of the wavelengths
L1 = (1.6454151, 1.6375023, 1.634056)
L2 = (1.6826679, 1.6727028, 1.6684517)
L3 = (1.4724225, 1.4675014, 1.4653096)
L4 = (1.7047568, 1.6890043, 1.6825401)
L5 = (1.5564776, 1.5481023, 1.5445412)
L6 = (1.6667799, 1.6578025, 1.6539374)
L7 = (1.5548378, 1.5488017, 1.5461301)

# radius of surface 1 and distance to the image
PATENT = (65.0, 41.11807499)
ZEMAX = (60.61502424, 34.75113055)


def table(first_radius, last_space):
    return [  # radius, thickness, glass
        (first_radius, 10.5, L1),
        (416.77, 0.5, None),
        (37.26, 11.7, L2),
        (104.34, 7.6, L3),
        (-247.0, 1.9, L4),
        (22.14, 11.95, None),
        (INF, 1.95, None),  # stop
        (1904.0, 3.4, L5),
        (59.85, 22.4, L6),
        (-22.06, 8.4, L7),
        (-89.06, last_space, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(version, wave=MAIN):
    lens = Optic("US1975678A/library-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table(*version), start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, is_stop=i == STOP,
            material=IdealMaterial(glass[wave]) if glass else "air",
        )  # fmt: skip
    lens.surfaces.add(index=len(table(*version)) + 1)
    lens.set_aperture("imageFNO", FNO)
    lens.fields.set_type("angle")
    for angle in ANGLES:
        lens.fields.add(y=angle)
    lens.wavelengths.add(WAVES[wave], is_primary=True)
    return lens


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    pupil = value(build(ZEMAX).paraxial.EPD())
    px = np.zeros(2)
    out = 0.0
    for wave, um in enumerate(WAVES):
        lens = build(ZEMAX, wave)
        lens.set_aperture("EPD", pupil)  # that of the main wavelength
        lens.ray_tracer.set_aiming("robust")
        for angle, shift, shrink in zip(ANGLES, VDY, VCY):
            py = shift + np.array([1.0, -1.0]) * (1 - shrink)
            rays = lens.trace_generic(0, angle / ANGLES[-1], px, py, um)
            x, y = np.ravel(rays.x), np.ravel(rays.y)
            out = max(out, float(np.max(np.hypot(x, y))))
    return out


lens = build(ZEMAX)
y, u = lens.paraxial.marginal_ray()
out = {"f": value(build(PATENT).paraxial.f2()), "zemax_f": abs(value(lens.paraxial.f2()))}
out["zemax_bf"] = -value(y[-2]) / value(u[-2])
out["zemax_ih"] = largest()
print(json.dumps(out))
