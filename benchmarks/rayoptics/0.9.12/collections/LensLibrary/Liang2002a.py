"""LensLibrary/Liang2002a: eight-element objective for a confocal microendoscope. RayOptics 0.9.12.

There is one wavelength, so every glass has the constant index listed in lens.md. The edge rays are
aimed at the edge of the stop here, because the package only aims the chief ray.
"""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import newton

NM = 1064.0
HEIGHTS = (0.0, 0.25, 0.5)
OBJECT = 5.63
STOP = 9
STOP_RADIUS = 1.8

BK7, SF10, LAK10, WATER = 1.5066348, 1.7021716, 1.7031108, 1.3262178
ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.015, BK7),
    (-3.616, 0.097, None),
    (-17.86, 2.143, SF10),
    (-5.997, 0.257, None),
    (5.666, 1.318, SF10),
    (0.0, 0.52, None),
    (-3.181, 2.31, SF10),
    (11.521, 0.597, None),
    (-4.158, 1.011, SF10),  # stop
    (-3.242, 0.437, None),
    (0.0, 1.0, SF10),
    (-7.331, 0.05, None),
    (3.2, 0.85, SF10),
    (7.614, 0.05, None),
    (1.436, 1.661, LAK10),
    (1.664, 0.45, WATER),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.1)  # only for the paraxial data
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=max(HEIGHTS), flds=list(HEIGHTS))
osp["wvls"] = WvlSpec([(NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for i, (radius, thickness, index) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *([index] if index else [])])
    if i == STOP:
        sm.set_stop()
sm.gaps[0].medium = ConstantIndex(1.473542, "object space")
sm.ifcs[-1].profile.r = -1.994  # curved image
opm.update_model()
data = opm["analysis_results"]["parax_data"].fod


def ray_from(height, slope):
    direction = np.array([0.0, slope, 1.0]) / math.hypot(slope, 1.0)
    return trace.trace(sm, np.array([0.0, height, 0.0]), direction, NM)[0]


def edge_ray(height, side):
    """Ray that meets the stop surface at the height side * STOP_RADIUS."""
    slope = newton(
        lambda s: ray_from(height, s)[STOP][0][1] - side * STOP_RADIUS, 0.2 * side, tol=1e-12
    )
    return ray_from(height, slope)


largest = max(
    math.hypot(point[0], point[1])
    for h in HEIGHTS
    for side in (1.0, -1.0)  # top and bottom edge rays
    for point in [edge_ray(h, side)[-1][0]]
)
print(json.dumps({"zemax_mag": float(abs(data.m)), "zemax_ih": float(largest)}))
