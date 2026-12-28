"""US6033079A/table-4: six aspheric mirrors for EUV lithography, NA 0.25. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTH = 0.0134
OBJECT_DISTANCE = 853.088868
OBJECT_NA = 0.0625
TOP = 124.0

ROWS = [  # radius, thickness, K, A6, A8, A10
    (-884.24901, -275.277118, -2.568087, -2.49449e-15, 3.26185e-20, -3.08806e-25),
    (-2079.98831, 247.349533, 61.688671, -6.8684e-14, -1.65948e-18, -1.62449e-23),
    (885.59434, -735.806697, -6.390777, 4.43004e-15, -9.81256e-20, 6.43453e-25),
    (1086.55528, 1291.683808, -0.011987, 8.4745e-19, 2.26667e-24, -6.15312e-30),
    (426.46618, -419.170197, 1.574688, 2.16838e-13, -8.55144e-18, 1.90246e-22),
    (518.23488, 484.113983, 0.057682, 9.34362e-17, 4.67721e-22, 2.90089e-27),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US6033079A/table-4")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
for i, (radius, thickness, conic, *terms) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        conic=conic,
        surface_type="even_asphere",
        coefficients=[0.0, 0.0, *terms],  # starts with r^2
        tol=1e-12,  # the default of 1e-6 mm gives path errors of 0.04 waves at 13.4 nm
        material="mirror",
        is_stop=i == 2,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("objectNA", OBJECT_NA)
lens.fields.set_type("object_height")
for height in (116, 118, 120, 122, TOP):
    lens.fields.add(y=height)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief(height):
    return lens.trace_generic(0, height / TOP, 0, 0, WAVELENGTH)


def image_height(height):
    return abs(value(chief(height).y))


def wavefront(height):
    """RMS in waves at the printed image plane, with piston and tilt removed."""
    field = (0, height / TOP)
    opd = OPD(lens, field, WAVELENGTH, distribution="uniform", num_rays=61)
    waves = array(opd.get_data(field, WAVELENGTH).opd)
    x, y = array(opd.distribution.x), array(opd.distribution.y)
    terms = np.c_[np.ones_like(x), x, y]
    return (waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]).std()


ring = image_height(120) / 120  # magnification of the ring at 120 mm
out = {"magnification": ring}
errors = [wavefront(h) for h in (116, 118, 120, 122, 124)]
for h, error in zip((116, 118, 120, 122, 124), errors):
    out[f"wfe_{h}"] = error
out["wfe_composite"] = math.sqrt(np.mean(np.square(errors)))
for step in range(11):
    h = 116 + 0.8 * step
    out[f"dist_{h:.1f}".replace(".", "p")] = 1e6 * (image_height(h) - ring * h)

chief(120)
direction = np.array([array(getattr(lens.surfaces, k)) for k in "LMN"]).T  # after each surface
out["inc_0"] = math.degrees(math.acos(abs(direction[0, 2])))
for i in range(1, 7):
    turn = np.clip(direction[i - 1] @ direction[i], -1, 1)
    out[f"inc_{i}"] = 90 - math.degrees(math.acos(turn)) / 2
print(json.dumps(out))
