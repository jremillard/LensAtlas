"""US6033079A/table-4: six aspheric mirrors for EUV lithography. RayOptics 0.9.12."""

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
OBJECT = 853.088868
FIELDS = [116.0, 118.0, 120.0, 122.0, 124.0]
STOP = 2

ROWS = [  # radius, thickness, K, A6, A8, A10
    (-884.24901, -275.277118, -2.568087, -2.49449e-15, 3.26185e-20, -3.08806e-25),
    (-2079.98831, 247.349533, 61.688671, -6.8684e-14, -1.65948e-18, -1.62449e-23),
    (885.59434, -735.806697, -6.390777, 4.43004e-15, -9.81256e-20, 6.43453e-25),
    (1086.55528, 1291.683808, -0.011987, 8.4745e-19, 2.26667e-24, -6.15312e-30),
    (426.46618, -419.170197, 1.574688, 2.16838e-13, -8.55144e-18, 1.90246e-22),
    (518.23488, 484.113983, 0.057682, 9.34362e-17, 4.67721e-22, 2.90089e-27),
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
