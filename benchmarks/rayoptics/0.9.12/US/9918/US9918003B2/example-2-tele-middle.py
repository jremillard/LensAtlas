"""Camera lens, 6 elements, 10.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.64583

ASPHERES = {  # surface: K, A4, A6
    1: (8.00699, -0.00147327, 7.30169e-05),
    2: (-36.5224, -0.000544314, 5.29084e-05),
    3: (-3.2783, 0.000982143, 1.93818e-05),
    4: (-1.26439, 0.00125692, -7.42342e-06),
    6: (-5.37243, 0.0010093, 8.59265e-05),
    7: (-90.0, 0.00244487, 0.000102366),
    8: (-5.01056, 0.00862296, 6.49491e-05),
    9: (0.61497, 0.00264291, 0.000435217),
    10: (0.718277, 0.00335315, -0.000154486),
    11: (1.51189, 0.00561145, -0.000170734),
    12: (0.904194, -0.00662979, -0.00015575),
    13: (-0.00657254, -0.00921593, 2.82444e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-15.0, 1.3, 1.72916),  # 1
    (17.96, 1.95, None),
    (6.796, 1.4, 1.5924),
    (-7.146, 0.97, None),
    (0.0, 0.2, None),  # 5
    (-14.236, 0.8, 1.80518),
    (-98.169, 0.2, None),
    (5.334, 1.2, 1.64),
    (4.199, 1.35, None),
    (5.372, 1.8, 1.5924),  # 10
    (9.899, 1.28, None),
    (5.128, 1.0, 1.84666),
    (3.875, 4.547645, None),  # 13
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
out["bf"] = focus(lens)
lens = build(ROWS, angle=20.26)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
