"""Wide-angle lens, 10 elements, 6.9 mm, f/3.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.90608

ASPHERES = {  # surface: K, A4, A6, A8
    1: (10.2695, 6.5208e-08, 4.5111e-09, 0.0),
    2: (-1.6591, 0.0, 0.0, 0.0),
    4: (1.738, 0.00015432, 3.8186e-07, 0.0),
    19: (-22.6774, -0.00013542, 5.0739e-06, -6.228e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.6582, 1.8, 1.76802),  # 1
    (11.1606, 10.6, None),
    (-41.8065, 3.2, 1.76802),
    (17.5136, 3.8, None),
    (14.4408, 2.3, 1.92286),  # 5
    (23.094, 11.9986, None),
    (13.219, 1.5, 1.755),
    (37.929, 1.5974, None),
    (0.0, 1.5, None),
    (21.6826, 6.5, 1.49782),  # 10
    (-9.3713, 1.0, 1.883),
    (-50.0183, 1.42, None),
    (11.9486, 1.2, 1.90366),
    (7.9899, 2.5, 1.49782),
    (-409.7597, 1.25, None),  # 15
    (-5817.7134, 1.8, 1.49782),
    (-17.31, 0.4, None),
    (-13.7854, 1.2, 1.76802),
    (-21.3255, 14.6664, None),  # 19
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
lens = build(ROWS, angle=49.415)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
