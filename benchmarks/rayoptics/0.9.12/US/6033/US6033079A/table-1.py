"""US6033079A/table-1: six aspheric mirrors for EUV lithography. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.analyses import eval_wavefront
from scipy.optimize import newton

WVL = 13.4
NA = 0.0625
OBJECT = 787.392402
FIELDS = [116.0, 118.0, 120.0, 122.0, 124.0]
STOP = 2

ROWS = [  # radius, thickness, K, A6, A8, A10, A12
    (-3450.93589, -630.155208, -38.299224, 2.82365e-16, 7.30144e-21, 5.44186e-26, -2.47051e-30),
    (1532.71144, 630.310821, -15.017493, -7.9776e-15, -7.00433e-20, -7.84265e-25, 2.23019e-30),
    (653.21356, -702.980548, 0.146559, 5.7614e-16, -1.22689e-19, 5.60985e-24, -1.58267e-28),
    (1129.74922, 1368.678937, 0.013731, 5.14091e-18, -3.16462e-23, 1.28041e-28, -2.57739e-34),
    (469.71111, -441.069409, 5.109912, -9.74662e-14, -8.38936e-18, -2.89808e-22, -3.55934e-26),
    (535.82146, 487.822906, 0.126157, 1.41195e-16, 9.54716e-22, 5.95577e-27, 7.43605e-33),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
# RayOptics takes the object NA as the slope of the marginal ray, so give the tangent.
osp["pupil"] = PupilSpec(osp, key=["object", "NA"], value=math.tan(math.asin(NA)))
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=124.0, flds=FIELDS)
osp["wvls"] = WvlSpec([(WVL, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, conic, *terms) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, "REFL"])
    sm.ifcs[i].profile = EvenPolynomial(r=radius, cc=conic, coefs=[0.0, 0.0, *terms])  # from r^2
    if i == STOP:
        sm.set_stop()
opm.update_model()


def chief_ray(height):
    """The ray from the object point through the center of the stop."""

    def launch(slope):
        direction = np.array([0.0, slope, 1.0]) / math.hypot(slope, 1.0)
        return trace.trace(sm, np.array([0.0, height, 0.0]), direction, WVL)[0]

    slope = newton(lambda u: launch(u)[STOP][0][1], -0.07, tol=1e-15, maxiter=100)
    return launch(slope)


def wavefront_error(fld):
    """RMS in waves with piston and tilt removed."""
    grid = eval_wavefront(opm, fld, WVL, 0.0, num_rays=61, check_apertures=False)
    x, y, waves = (np.array(grid[..., k], dtype=float) for k in range(3))
    ok = np.isfinite(waves) & (np.hypot(x, y) <= 1 + 1e-9)
    x, y, waves = x[ok], y[ok], waves[ok]
    terms = np.c_[np.ones_like(x), x, y]
    waves = waves - terms @ np.linalg.lstsq(terms, waves, rcond=None)[0]
    return float(np.sqrt(np.mean(waves**2)))


out = {"magnification": abs(float(opm["analysis_results"]["parax_data"].fod.m))}
errors = [wavefront_error(fld) for fld in osp["fov"].fields]
for height, error in zip(FIELDS, errors):
    out[f"wfe_{height:.0f}"] = error
out["wfe_composite"] = float(np.sqrt(np.mean(np.square(errors))))

ring = chief_ray(120.0)
scale = abs(float(ring[-1][0][1])) / 120.0
for k in range(11):
    height = (1160 + 8 * k) / 10
    image = abs(float(chief_ray(height)[-1][0][1]))
    out[f"dist_{height:.1f}".replace(".", "p")] = (image - scale * height) * 1e6  # nm

out["inc_0"] = math.degrees(math.acos(abs(ring[0][1][2])))
for i in range(1, 7):
    cosine = abs(float(np.dot(ring[i - 1][1], ring[i][3])))
    out[f"inc_{i}"] = math.degrees(math.acos(cosine))
print(json.dumps(out))
