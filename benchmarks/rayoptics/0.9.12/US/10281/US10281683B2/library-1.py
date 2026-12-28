"""US10281683B2/library-1: six-element phone lens, f = 4.51, f/1.68. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 20.25, 40.5)
EPD = 2.68
STOP = 3
START = 2.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 4.0

L1 = L3 = L5 = L6 = (1.545, 56.0)
L2 = L4 = (1.661, 20.4)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, 1, ()),
    (0.0, 0.4759, ()),
    (0.0, -0.4759, ()),  # stop
    (2.2807, 0.7023, L1, 0, 1.400407e-04, -2.874932e-03, 8.591565e-03, -7.70953e-03, 3.398327e-03, -5.911396e-04),
    (6.4502, 0.4002, (), 0, -1.774044e-02, 1.114244e-02, -8.412104e-03, 3.928201e-03, -5.330747e-04, -2.233758e-04),
    (3.4806, 0.27, L2, 0, -1.047521e-01, -5.338767e-03, 1.266271e-02, -1.084964e-03, -1.347644e-03),
    (2.4649, 0.1633, (), 0, -7.172266e-02, -1.704263e-02, 3.367332e-02, -1.864968e-02, 3.007473e-03),
    (35.5203, 0.6987, L3, 0, 2.701418e-02, 7.438753e-03, -1.987469e-02, 2.191538e-02, -1.629381e-02, 4.906629e-03, -4.552064e-04),
    (-4.2925, 0.5979, (), 0, 4.510428e-03, 2.112762e-02, -3.90581e-02, 3.441951e-02, -1.654885e-02, 3.517169e-03, -2.179444e-04),
    (-2.0342, 0.36, L4, -9.513408, 9.526052e-03, -1.055262e-02, -1.127278e-02, 9.330208e-03, -1.927536e-03, -5.858296e-04, 1.388762e-04),
    (-2.9113, 0.05, (), 0, 2.752707e-02, -1.890998e-02, -4.949452e-03, 9.323745e-03, -3.476116e-03, 3.368697e-04, 2.721256e-05),
    (2.1215, 0.6038, L5, -1, -8.47198e-02, 5.117806e-02, -3.835797e-02, 1.155769e-02, 3.633475e-04, -1.21613e-03, 3.186663e-04, -3.377138e-05, 1.300412e-06),
    (3.9866, 0.6618, (), 0, -4.772999e-03, 1.163544e-02, -2.515107e-02, 1.405819e-02, -4.244921e-03, 7.638757e-04, -8.143673e-05, 4.773803e-06, -1.200065e-07),
    (4.7486, 0.5109, L6, -1, -1.822094e-01, 7.427701e-02, -2.684964e-02, 8.036824e-03, -1.60968e-03, 2.01343e-04, -1.513545e-05, 6.266069e-07, -1.098847e-08),
    (1.7799, 0.2311, (), -1, -1.83242e-01, 8.153634e-02, -2.991474e-02, 7.584544e-03, -1.250846e-03, 1.316853e-04, -8.548754e-06, 3.116102e-07, -4.866188e-09),
    (0.0, 0.2, FILTER),
    (0.0, 0.55, ()),
]  # fmt: skip


def build(rows, object_distance, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(first, last):
    """Surfaces first to last in air."""
    return build(ROWS[first - 1 : last], 1e10, stop=1)["analysis_results"]["parax_data"].fod.efl


fod = build(ROWS, 1e10)["analysis_results"]["parax_data"].fod
lens = build(ROWS, START)["seq_model"]


def field(angle):
    """Direction and paraxial entrance pupil centre on the start plane, angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    return direction, -math.tan(angle) * (fod.enp_dist + START)


def chief_height(angle):
    """Real chief ray, aimed at the stop centre."""
    direction, y = field(angle)
    for _ in range(30):
        ray = trace.trace(lens, np.array([0.0, y, 0.0]), direction, WAVELENGTHS[1])[0]
        miss = ray[STOP][0][1]
        if abs(miss) < 1e-10:
            return abs(float(ray[-1][0][1]))
        moved = trace.trace(lens, np.array([0.0, y + 1e-7, 0.0]), direction, WAVELENGTHS[1])[0]
        y -= miss * 1e-7 / (moved[STOP][0][1] - miss)
    raise RuntimeError("chief ray not aimed")


guess = math.atan(IMAGE_HEIGHT / fod.efl)
try:
    angle = brentq(lambda a: chief_height(a) - IMAGE_HEIGHT, 0.9 * guess, 1.05 * guess)
except (TraceError, ValueError):  # the chief ray is lost near this height
    angle = math.nan

scale = chief_height(1e-3) / math.tan(1e-3)  # height of a small angle, in the image plane
print(
    json.dumps(
        {
            "f": fod.efl,
            "f_f1": fod.efl / focal_length(4, 5),
            "f_f3": fod.efl / focal_length(8, 9),
            "dist": 100 * (IMAGE_HEIGHT / (scale * math.tan(angle)) - 1),
        }
    )
)
