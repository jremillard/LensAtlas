"""Zoom lens, 26 elements, 103.006 to 388.015 mm, f/4.12 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # entrance pupil diameter, d6, d19, d35, d37, d41, d43
    1: (24.999, 1.0, 18.8597, 13.4231, 27.6086, 11.7, 1.070227),
    2: (38.6643, 41.1, 12.4399, 9.3753, 20.6617, 29.1146, 0.946597),
    3: (59.7817, 66.9974, 1.8, 2.0, 15.9138, 51.8778, 1.091415),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    36: (0.0, 4.50634e-05, -5.17727e-07, 2.7571e-09, -7.82291e-12),
    37: (0.0, 4.71906e-05, -4.64808e-07, 1.74656e-09, -4.65745e-12),
}  # fmt: skip


def rows(d6, d19, d35, d37, d41, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (109.1237, 2.2, 1.8061),  # 1
        (67.4482, 0.5, None),
        (67.1064, 6.8521, 1.497),
        (293.8739, 0.2, None),
        (140.7575, 5.3117, 1.497),  # 5
        (-525.2309, d6, None),
        (45.8345, 5.3048, 1.80518),
        (-286.9494, 0.01, 1.56732),
        (-286.9494, 0.8, 1.62004),
        (42.4779, 17.5285, None),  # 10
        (-250.4296, 0.8, 1.84666),
        (37.6982, 0.01, 1.56732),
        (37.6982, 2.4805, 1.56732),
        (137.2689, 9.3079, None),
        (-42.056, 1.5008, 1.80518),  # 15
        (-30.1339, 0.2, None),
        (-32.2581, 0.8, 1.56883),
        (90.517, 1.7059, None),
        (0.0, d19, None),
        (38.0993, 4.7877, 1.497),  # 20
        (-53.1827, 0.4, None),
        (53.7872, 5.0301, 1.54814),
        (-30.8942, 0.01, 1.56732),
        (-30.8942, 0.8, 1.90366),
        (-738.2469, 2.3981, None),  # 25
        (-63.6524, 0.8, 1.83481),
        (22.2633, 0.01, 1.56732),
        (22.2633, 4.9937, 1.69895),
        (-128.8421, 16.6142, None),
        (120.6959, 4.3665, 1.51742),  # 30
        (-30.6254, 0.2, None),
        (38.9402, 4.9457, 1.51823),
        (-32.8577, 0.01, 1.56732),
        (-32.8577, 0.8, 1.90366),
        (-865.4862, d35, None),  # 35
        (88.833, 0.8, 1.4971),
        (20.4488, d37, None),
        (-84.8482, 0.8, 1.8042),
        (25.9637, 0.01, 1.56732),
        (25.9637, 2.9204, 1.84666),  # 40
        (245.5018, d41, None),
        (0.0, 4.2, 1.5168),
        (0.0, d43, None),  # 43
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=5.9002)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
