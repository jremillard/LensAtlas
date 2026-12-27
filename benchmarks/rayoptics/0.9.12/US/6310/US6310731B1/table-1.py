"""US6310731B1/table-1: anamorphic cinema projection lens. RayOptics 0.9.12.

First-order data only cover the YZ plane, so both directions are taken from real rays 0.01 mm
from the axis. Only one wavelength is used, so the glasses are constant indices.
"""

import json

import numpy as np
from rayoptics.elem.profiles import YToroid
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

E_NM = 546.0740
X = "cylinder X"
START = 10.0  # distance from the start of the rays to the first surface

ROWS = [  # radius (0 is flat), thickness, index at the e line, shape
    (-101.3, 4.0, 1.591, X),
    (50.0, 7.7, 1.762, X),
    (87.3, 71.3, None, X),
    (0.0, 4.4, 1.711, None),
    (122.4, 9.5, 1.716, X),
    (-122.4, 2.0, None, X),
    (38.4, 6.0, 1.681, None),
    (-783.3, 0.1, None, None),
    (35.9, 3.8, 1.758, None),
    (55.5, 2.2, None, None),
    (-575.3, 9.2, 1.624, None),
    (18.8, 6.1, None, None),  # stop
    (-18.5, 1.5, 1.704, None),
    (70.7, 1.7, None, None),
    (99.6, 4.4, 1.792, None),
    (-26.0, 0.3, None, None),
    (115.2, 3.9, 1.732, None),
    (-53.2, 43.3, None, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=60.6 / 2)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
osp["wvls"] = WvlSpec([(E_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, (radius, thickness, index, shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius if shape is None else 0.0, thickness, *([index] if index else [])])
    if shape == X:
        # A flat curve in YZ that is swept with the radius of the cylinder in XZ.
        sm.ifcs[sm.cur_surface].profile = YToroid(c=0.0, cR=1 / radius)
    if i == 12:
        sm.set_stop()
opm.update_model()


def first_order(x, y):
    """Focal length and distance from the last surface to the focus."""
    ray, _, _ = trace.trace(sm, np.array([x, y, 0.0]), np.array([0.0, 0.0, 1.0]), E_NM)
    axis = 0 if x else 1
    height = ray[-1][0][axis]
    direction = ray[-2][1]
    slope = direction[axis] / direction[2]
    return float(-(x or y) / slope), float(ROWS[-1][1] - height / slope)


f_y, bf_y = first_order(0.0, 0.01)
f_x, bf_x = first_order(0.01, 0.0)
print(json.dumps({"f_y": f_y, "f_x": f_x, "ratio": f_y / f_x, "bf_y": bf_y, "bf_x": bf_x}))
