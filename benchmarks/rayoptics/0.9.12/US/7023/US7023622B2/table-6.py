"""US7023622B2/table-6: four-element miniature microscope objective, PPNN. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WVL = 550.0
NA = 0.6
OBJECT = 0.15
STOP = 6
N_BK7 = 1.5185224
COC = ConstantIndex(1.5357263, "COC")
POLYSTYR = ConstantIndex(1.5945306, "POLYSTYR")

ROWS = [  # radius (0 is flat), thickness, material, K, then A4, A6, A8
    (0.0, 0.15, None, None),
    (-23.26136, 0.9217052, COC, None),
    (-0.6276505, 0.2880671, None, -0.888),
    (4.496001, 1.171553, COC, 8.129),
    (-1.129526, 0.0561837, None, -5.95),
    (-2.864257, 1.536427, POLYSTYR, 0.0, 4.1e-01, -2.1e-01, 3.1e-02),  # stop
    (-9.683873, 0.9455018, None, -209.664),
    (1.743356, 2.240533, COC, 0.0, -1.9e-01, -1.1e-01, -9.9e-02),
    (0.5305556, 1.417645, None, -2.247),
]


def build(object_distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.1)
    osp["fov"] = FieldSpec(osp, key=["object", "height"], value=0.11, flds=[0.0, 0.055, 0.11])
    osp["wvls"] = WvlSpec([(WVL, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    sm.gaps[0].medium = ConstantIndex(N_BK7, "BK7")
    for i, (radius, thickness, material, conic, *terms) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *([material] if material else [])])
        if terms:
            sm.ifcs[i].profile = EvenPolynomial(r=radius, cc=conic, coefs=[0.0, *terms])  # from r^2
        elif conic is not None:
            sm.ifcs[i].profile = Conic(r=radius, cc=conic)
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


lens = build(OBJECT)
sm = lens["seq_model"]
fod = lens["analysis_results"]["parax_data"].fod
# The rays of an object point fill the paraxial entrance pupil. NA = n sin(u) on the axis.
DISTANCE = OBJECT + fod.enp_dist
RADIUS = math.tan(math.asin(NA / N_BK7)) * DISTANCE


def image_point(height, px, py):
    direction = np.array([px * RADIUS, py * RADIUS - height, DISTANCE])
    direction /= np.linalg.norm(direction) * np.sign(direction[2])
    try:
        ray, _, _ = trace.trace(sm, np.array([0.0, height, 0.0]), direction, WVL)
    except TraceError:
        return None
    return ray[-1][0][:2]


def largest_distance():
    points = [
        image_point(h, 0.0, py)
        for h in (0.0, 0.055, 0.11)
        for py in (1.0, -1.0)  # top and bottom edge rays
    ]
    return float(max(np.hypot(*p) for p in points if p is not None))


far = build(1e10)["analysis_results"]["parax_data"].fod
out = {"zemax_f": abs(float(far.efl))}
out["zemax_bf"] = float(far.bfl)
out["zemax_mag"] = abs(float(fod.m))
out["zemax_ih"] = largest_distance()
print(json.dumps(out))
