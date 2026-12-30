"""Miniature camera lens, 6 elements, 4.567 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.53722

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.688613, -0.0109361, 0.00349234, -0.00283966, 0.00198391, 0.0, 0.0),
    3: (-19.915022, 0.00983843, 0.00628308, 0.00353996, 0.000567911, 0.0, 0.0),
    5: (-13.44476, 0.0220904, 0.00532584, 0.0052828, -0.000947909, 0.0, 0.0),
    6: (7.106845, -0.0148147, -0.000906469, -0.00270656, -8.02943e-05, 0.0, 0.0),
    7: (-40.457117, -0.0283855, 0.00122031, -0.00470092, 0.000565341, 0.0, 0.0),
    8: (1.183058, -0.00469319, 0.0117297, 0.00356253, -0.000270168, 0.0, 0.0),
    9: (-49.998983, -0.0468223, -0.012752, 0.0153523, -0.00314722, 0.0, 0.0),
    10: (-49.998565, -0.0367367, -0.0241578, 0.000323851, 0.00345202, 0.0, 0.0),
    11: (-9.182223, -0.0157972, -0.00489652, -0.0119851, -0.000766093, 0.00439237, -0.000888106),
    12: (-2.455477, -0.019363, -0.00175618, -0.00049876, 5.81798e-05, 2.77543e-05, 8.31965e-07),
    13: (-8.067073, -0.0569836, 0.00456807, 0.000569979, -5.99545e-05, -1.99383e-05, 1.16609e-06),
    14: (-15.880321, -0.0171781, 0.00115717, -5.45157e-05, -2.63177e-06, 7.42974e-08, -2.69447e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.40716, None),  # 1
    (2.27307, 0.394773, 1.565),
    (4.65508, 0.01239, None),
    (0.0, 0.124577, None),  # 4: stop
    (3.59593, 0.453114, 1.514),  # 5
    (5.6749, 0.397828, None),
    (-5.77552, 0.200007, 1.65),
    (-18.0473, 0.119083, None),
    (5.72257, 0.328248, 1.53),
    (8.57553, 0.243133, None),  # 10
    (-10.1296, 1.316284, 1.565),
    (-1.90329, 1.082655, None),
    (-3.38047, 0.485365, 1.54),
    (3.41628, 0.4, None),
    (0.0, 0.2, 1.517),  # 15
    (0.0, 0.231045, None),  # 16
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=40.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
