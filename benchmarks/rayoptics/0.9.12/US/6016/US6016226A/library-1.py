"""US6016226A/library-1: microscope objective, f = 1. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
EPD = 1.2467
STOP = 8
START = 5.0  # object plane in front of the first vertex for the traced rays
IMAGE_HEIGHT = 0.075

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.996, 2.37, (1.84666, 23.8)),
    (-2.359, 1.1, (1.72916, 54.7)),
    (4.68, 3.7, ()),
    (-7.0, 3.0, (1.84666, 23.8)),
    (-3.654, 1.0, (1.72916, 54.7)),
    (50.143, 10.38, ()),
    (-105.29, 4.4, (1.456, 90.3)),
    (-11.998, 0.5, ()),
    (-190.02, 1.0, (1.7725, 49.6)),
    (17.926, 5.2, (1.456, 90.3)),
    (-33.12, 0.4, ()),
    (87.434, 6.0, (1.497, 81.6)),
    (-15.994, 1.1, (1.804, 46.6)),
    (0.0, 0.3, ()),
    (21.737, 6.7, (1.456, 90.3)),
    (-73.71, 1.5, (1.7433, 49.2)),
    (18.6, 9.3, (1.456, 90.3)),
    (-30.654, 0.22, ()),
    (41.109, 7.9, (1.456, 90.3)),
    (-24.465, 1.5, (1.6935, 53.3)),
    (421.0, 0.54, ()),
    (128.56, 4.3, (1.497, 81.6)),
    (-43.495, 0.22, ()),
    (39.71, 3.1, (1.456, 90.3)),
    (171.29, 0.22, ()),
    (23.742, 3.1, (1.456, 90.3)),
    (44.992, 0.24, ()),
    (16.498, 4.0, (1.755, 52.3)),
    (35.994, 14.80771882, ()),
]


def build(rows, object_distance, stop=STOP):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=3.0, flds=[0.0, 2.1, 3.0])
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


fod = build(ROWS, 1e10)["analysis_results"]["parax_data"].fod
front = build(ROWS[:6], 1e10, stop=1)["analysis_results"]["parax_data"].fod.efl
lens = build(ROWS, START)["seq_model"]


def chief(angle):
    """Image height and stop miss of the real ray aimed at the stop centre, angle in radians."""
    direction = np.array([0.0, math.sin(angle), math.cos(angle)])
    y = -math.tan(angle) * (fod.enp_dist + START)
    for _ in range(30):
        ray = trace.trace(lens, np.array([0.0, y, 0.0]), direction, WAVELENGTHS[1])[0]
        miss = ray[STOP][0][1]
        if abs(miss) < 1e-10:
            return abs(float(ray[-1][0][1]))
        moved = trace.trace(lens, np.array([0.0, y + 1e-7, 0.0]), direction, WAVELENGTHS[1])[0]
        y -= miss * 1e-7 / (moved[STOP][0][1] - miss)
    raise RuntimeError("chief ray not aimed")


guess = math.atan(IMAGE_HEIGHT / fod.efl)
angle = brentq(lambda a: chief(a) - IMAGE_HEIGHT, 0.5 * guess, 1.3 * guess)
scale = chief(1e-3) / math.tan(1e-3)  # height of a small angle, in the image plane
distortion = 100 * (IMAGE_HEIGHT / (scale * math.tan(angle)) - 1)

print(json.dumps({"f": fod.efl, "f_1_6": front, "wd": fod.bfl, "dist": distortion}))
