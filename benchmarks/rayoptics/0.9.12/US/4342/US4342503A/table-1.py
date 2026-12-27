"""US4342503A/table-1: two-element catadioptric telescope. 1 unit = 1 mm. RayOptics 0.9.12.

The rays start on a plane 1 mm in front of the lens.
"""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import minimize_scalar

D_NM = 587.5618
WAVELENGTHS = (365.0, 450.0, D_NM, 750.0, 1014.0)
EPD = 4.04
HALF_FIELD = 1.5

R36, R38, R42, R44 = -5.9726, -10.2851, -15.5658, -10.1143
A36 = [0.0, -2.9920e-03, 6.7279e-04, -1.4995e-04, 1.1729e-05]  # starts with r^2
A44 = [0.0, -1.4761e-04, 1.0064e-05, -1.4115e-06, 8.2068e-08]
FRONT, BACK, GAP, BACK_FOCUS = 0.1244, 0.2489, 3.2261, 0.0059
BK7 = ("N-BK7", "Schott")

ROWS = [  # radius, thickness, medium, asphere
    (R36, FRONT, BK7, A36),  # stop
    (R38, GAP, None, None),
    (R42, BACK, BK7, None),
    (R44, -BACK, ("REFL",), A44),
    (R42, -GAP, None, None),
    (R38, -FRONT, BK7, None),
    (R36, FRONT, ("REFL",), A36),
    (R38, GAP + BACK + BACK_FOCUS, None, None),
]


def build(object_distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=2)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for i, (radius, thickness, medium, asphere) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(medium or ())])
        if asphere:
            sm.ifcs[i].profile = EvenPolynomial(r=radius, coefs=asphere)
        if i == 1:
            sm.set_stop()
    opm.update_model()
    return opm


focal = abs(build(1e10)["analysis_results"]["parax_data"].fod.efl)
lens = build(1.0)["seq_model"]


def launch(px, py, angle, wavelength):
    """Position and slopes at the printed image plane. The pupil is at the first vertex."""
    a = math.radians(angle)
    direction = np.array([0.0, math.sin(a), math.cos(a)])
    start = np.array([px * EPD / 2, py * EPD / 2 - math.tan(a), 0.0])
    ray, _, _ = trace.trace(lens, start, direction, wavelength)
    point, after = ray[-1][0], ray[-2][1]
    return point[0], point[1], after[0] / after[2], after[1] / after[2]


def bundle(angle, count=61):
    """Rays on a square grid outside the obscuration, which is half the pupil wide."""
    grid = np.linspace(-1, 1, count)
    points = [(px, py) for px in grid for py in grid if 0.5 <= math.hypot(px, py) <= 1]
    return np.array([launch(px, py, angle, w) for px, py in points for w in WAVELENGTHS]).T


def diameter(rays, shift):
    x, y = rays[0] + shift * rays[2], rays[1] + shift * rays[3]
    return 2 * np.quantile(np.hypot(x - x.mean(), y - y.mean()), 0.8)


bundles = {angle: bundle(angle) for angle in (0.0, 0.75, 1.5)}
best = minimize_scalar(
    lambda s: diameter(bundles[0.0], s), bounds=(-0.2, 0.1), method="bounded",
    options={"xatol": 1e-6},
).x  # fmt: skip
arcsec = {k: math.degrees(diameter(v, best) / focal) * 3600 for k, v in bundles.items()}


def height(angle):
    _, y, _, slope = launch(0.0, 0.0, angle, D_NM)
    return abs(y + best * slope)


small = 0.01
ideal = height(small) / math.tan(math.radians(small)) * math.tan(math.radians(HALF_FIELD))
print(json.dumps({
    "length_ratio": (FRONT + GAP + BACK + BACK_FOCUS) / focal,
    "image": float(BACK_FOCUS + best),
    "d80_axis": float(arcsec[0.0]),
    "d80_field": float(max(arcsec.values())),
    "distortion": 100 * float(height(HALF_FIELD) / ideal - 1),
}))
