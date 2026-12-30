"""Zoom lens, 18 elements, 18.5 to 137.2 mm, f/3.23 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d13, d15, d21, d24, d31
    1: (5.72755, 1.5, 3.056, 27.0, 2.5, 13.683, 38.017822),
    2: (13.1879, 27.643, 4.3, 7.501, 9.585, 6.598, 69.513577),
    3: (23.0976, 46.848, 7.199, 3.0, 11.183, 5.0, 78.410297),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.02178e-06, -1.91245e-08, 5.41632e-11, -7.16953e-14),
    14: (0.0, 6.73106e-06, 1.51641e-08, -6.05979e-11, 0.0),
    22: (0.0, 6.96942e-06, 4.75469e-10, 2.28841e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (240.0, 2.0, 1.800999),  # 1
        (52.7117, 8.1, 1.49782),
        (-443.0237, 0.1, None),
        (64.5223, 6.447, 1.696797),
        (-936.2592, d5, None),  # 5
        (500.0, 0.15, 1.55389),
        (822.4858, 1.2, 1.772499),
        (18.2758, 5.256, None),
        (-165.4567, 1.0, 1.816),
        (19.8601, 3.118, 1.622049),  # 10
        (32.0132, 1.0, None),
        (29.4566, 4.897, 1.84666),
        (-55.0484, d13, None),
        (-49.4019, 1.0, 1.816),
        (61.9839, d15, None),  # 15
        (0.0, 0.4, None),
        (48.3794, 3.113, 1.639999),
        (-39.1683, 0.1, None),
        (26.2287, 4.086, 1.48749),
        (-26.5392, 1.0, 1.84666),  # 20
        (-148.2799, d21, None),
        (-42.1109, 1.0, 1.729157),
        (16.2392, 2.676, 1.85026),
        (40.3742, d24, None),
        (-302.1886, 4.124, 1.49782),  # 25
        (-25.5978, 0.1, None),
        (141.8594, 2.868, 1.557443),
        (-91.1593, 0.1, None),
        (62.4497, 6.548, 1.48749),
        (-19.7577, 1.301, 1.834807),  # 30
        (-154.3786, d31, None),  # 31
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
lens = build(table, epd=epd, angle=39.05)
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
