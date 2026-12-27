"""US6310731B1/table-3: anamorphic cinema projection lens. RayOptics 0.9.12.

First-order data only cover the YZ plane, so both directions are taken from real rays 0.01 mm
from the axis. Only the e line is used, so the glasses are constant indices.
"""

import json

import numpy as np
from rayoptics.elem.profiles import YToroid
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

E_NM = 546.074
START = 10.0  # distance from the start of the rays to the first surface

ROWS = [  # radius in YZ (0 is flat), thickness, index at the e line, radius in XZ of a cylinder
    (0.0, 4.8, 1.623, -151.9),
    (0.0, 13.0, 1.624, 40.0),
    (0.0, 86.2, None, 137.5),
    (0.0, 4.5, 1.624, None),
    (0.0, 11.2, 1.623, 101.3),
    (0.0, 2.0, None, -137.5),
    (68.5, 9.0, 1.643, None),
    (-690.3, 0.1, None, None),
    (54.8, 5.6, 1.758, None),
    (117.0, 4.0, None, None),
    (-1869.5, 13.2, 1.652, None),
    (33.4, 8.9, None, None),  # stop
    (-36.2, 1.9, 1.652, None),
    (198.4, 5.2, None, None),
    (1488.1, 6.4, 1.758, None),
    (-49.7, 0.4, None, None),
    (124.8, 5.8, 1.622, None),
    (-81.6, 17.7, None, None),
    (-151.9, 4.0, 1.652, None),  # cylinders with power in YZ from here
    (-122.0, 23.8, None, None),
    (-89.9, 2.9, 1.489, None),
    (300.2, 17.3, None, None),
]
CYLINDERS_Y = (19, 20, 21, 22)

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=24.15)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
osp["wvls"] = WvlSpec([(E_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = START
for i, (radius, thickness, index, radius_x) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([index] if index else [])])
    if radius_x:
        # A flat curve in YZ that is swept with the radius of the cylinder in XZ.
        sm.ifcs[i].profile = YToroid(c=0.0, cR=1 / radius_x)
    if i in CYLINDERS_Y:
        # A curve in YZ that is not swept: straight in x.
        sm.ifcs[i].profile = YToroid(c=1 / radius, cR=0.0)
    if i == 12:
        sm.set_stop()
opm.update_model()


def focal_length(x, y):
    ray, _, _ = trace.trace(sm, np.array([x, y, 0.0]), np.array([0.0, 0.0, 1.0]), E_NM)
    axis = 0 if x else 1
    direction = ray[-2][1]
    return float(-(x or y) / (direction[axis] / direction[2]))


f_y, f_x = focal_length(0.0, 0.01), focal_length(0.01, 0.0)
print(json.dumps({"f_y": f_y, "f_x": f_x, "anamorphic_factor": f_y / f_x}))
