"""US6033079A/table-1: six aspheric mirrors for EUV lithography, NA 0.25. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.optic import Optic
from optiland.wavefront import OPD

INF = np.inf
WAVELENGTH = 0.0134
OBJECT_DISTANCE = 787.392402
OBJECT_NA = 0.0625
TOP = 124.0

ROWS = [  # radius, thickness, K, A6, A8, A10, A12
    (-3450.93589, -630.155208, -38.299224, 2.82365e-16, 7.30144e-21, 5.44186e-26, -2.47051e-30),
    (1532.71144, 630.310821, -15.017493, -7.9776e-15, -7.00433e-20, -7.84265e-25, 2.23019e-30),
    (653.21356, -702.980548, 0.146559, 5.7614e-16, -1.22689e-19, 5.60985e-24, -1.58267e-28),
    (1129.74922, 1368.678937, 0.013731, 5.14091e-18, -3.16462e-23, 1.28041e-28, -2.57739e-34),
    (469.71111, -441.069409, 5.109912, -9.74662e-14, -8.38936e-18, -2.89808e-22, -3.55934e-26),
    (535.82146, 487.822906, 0.126157, 1.41195e-16, 9.54716e-22, 5.95577e-27, 7.43605e-33),
]


def value(x):
    return float(np.ravel(x)[0])


def array(x):
    return np.asarray(x, dtype=float).ravel()


lens = Optic("US6033079A/table-1")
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
