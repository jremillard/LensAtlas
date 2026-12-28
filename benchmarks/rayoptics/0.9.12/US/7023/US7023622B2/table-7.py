"""US7023622B2/table-7: four-element miniature microscope objective of NA 0.9, PPNP. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WVL = 620.0
NA = 0.9
OBJECT = 0.15
STOP = 6
N_BK7 = 1.5155395
LAK10 = ConstantIndex(1.7177924, "LAK10")
COC = ConstantIndex(1.5323209, "COC")
POLYSTYR = ConstantIndex(1.5876183, "POLYSTYR")

ROWS = [  # radius (0 is flat), thickness, material, K, then A4, A6, A8
    (0.0, 0.1, None, None),
    (0.0, 1.0, LAK10, None),
    (-0.728, 0.05, None, -0.729),
    (2.538, 1.1175, LAK10, -2.669),
    (-1.999, 0.05, None, -5.409),
    (-2.527, 1.7237, POLYSTYR, 0.0, 3.42e-01, -2.04e-01, 5.3e-02),  # stop
    (2.936, 0.713, None, 12.886),
    (1.105, 2.5704, COC, 0.0, -1.75e-01, -5.5e-02, 0.0),
    (0.72, 1.4759, None, -1.92),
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
# RayOptics puts this pupil too close, because the object lies in glass.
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
small = 1e-3  # object height of the chief ray for the magnification in the given image plane
out = {"magnification": float(abs(image_point(small, 0.0, 0.0)[1])) / small}
out["zemax_f"] = abs(float(far.efl))
out["zemax_bf"] = float(far.bfl)
out["zemax_mag"] = abs(float(fod.m))
out["zemax_ih"] = largest_distance()
print(json.dumps(out))
