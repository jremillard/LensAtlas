"""Zoom lens, 15 elements, 16.48 to 77.6 mm, f/3.60531 to 5.76852. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d10, d15, d19, d24, d26
    1: (4.57104, 1.0, 27.0836, 1.6818, 3.1, 15.3044, 14.949192),
    2: (7.2317, 15.1832, 11.7542, 2.8279, 7.2982, 11.1062, 14.949077),
    3: (13.4523, 27.1818, 1.0008, 1.5826, 12.0993, 6.3054, 14.948499),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.79184e-06, -7.64307e-10, 0.0, 0.0),
    7: (0.0, 9.11328e-06, -1.60174e-07, 2.77825e-09, -1.90358e-11),
    15: (0.0, 9.14004e-05, 2.76016e-07, 6.22866e-10, 2.05654e-11),
    17: (0.0, -8.6338e-06, 2.84986e-07, -1.63225e-08, 3.33639e-10),
    26: (0.0, 1.11367e-05, -4.41687e-08, -1.22957e-11, 4.88463e-13),
}  # fmt: skip


def rows(d4, d10, d15, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.2503, 1.2, 1.84666),  # 1
        (29.7619, 8.7574, 1.72916),
        (-533.4328, 0.156, 1.5134),
        (-311.705, d4, None),
        (-416.281, 0.95, 1.91082),  # 5
        (12.3501, 4.0776, None),
        (-36.991, 1.2, 1.694),
        (29.684, 0.15, None),
        (21.3708, 2.4532, 1.94595),
        (152.7479, d10, None),  # 10
        (13.3548, 2.9793, 1.68893),
        (94.6486, 0.15, None),
        (27.102, 0.6, 1.90366),
        (9.8005, 3.1816, 1.5067),
        (190.7322, d15, None),  # 15
        (0.0, 3.5, None),
        (31.371, 3.1828, 1.587),
        (-10.0417, 0.5, 1.84666),
        (-17.9199, d19, None),
        (81.1322, 0.6, 1.91082),  # 20
        (13.774, 2.2291, None),
        (-10.4695, 0.5, 1.7725),
        (-423.5805, 3.2027, 1.7495),
        (-12.1271, d24, None),
        (22.2994, 5.3103, 1.5067),  # 25
        (-198.6113, d26, None),  # 26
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
lens = build(table, epd=epd, angle=36.5298)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=16.3173)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.5853)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
