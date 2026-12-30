"""Zoom lens, 7 elements, 6.331 to 17.312 mm, f/3.58 to 7.1. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d9, d13
    1: (1.77091, 7.485, 1.495, 0.551),
    2: (2.01255, 4.584, 0.5, 4.42),
    3: (2.43831, 0.905, 0.299, 8.233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00150512, 0.000643329, -5.24537e-05, 7.02653e-05),
    4: (0.0, 0.0111651, 0.00202226, -0.000291277, 0.00032375),
    10: (0.0, -0.00471934, -0.000100792, 0.000216727, 1.06804e-06),
    11: (0.0, -0.00780656, -0.00075219, 0.000300546, -3.21351e-05),
    12: (0.0, -0.00501676, -2.94759e-05, 1.02364e-05, 1.10577e-07),
    13: (0.0, -0.00757986, 0.000162809, -2.36264e-05, 1.36748e-06),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-12.6582, 0.6017, 1.4874),  # 1
        (19.588, d2, None),
        (2.6477, 1.3355, 1.58913),
        (9.6106, 0.1004, None),
        (11.097, 0.5, 1.8291),  # 5
        (2.0182, 0.01, 1.514),
        (2.0182, 1.6639, 1.56909),
        (-5.6982, 0.1001, None),
        (0.0, d9, None),
        (49.1135, 0.6, 1.53048),  # 10
        (2.8943, 1.5037, None),
        (5.1142, 1.1037, 1.53048),
        (6.1918, d13, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),  # 15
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
# From surface 13, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[12:-1])
lens = build(table, epd=epd, angle=29.503)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
