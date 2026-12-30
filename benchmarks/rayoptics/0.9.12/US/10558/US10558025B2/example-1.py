"""Zoom lens, 13 elements, 4.001 to 58.297 mm, f/1.42 to 3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d12, d17, d19, d21
    1: (2.82357, 0.401, 33.728, 10.618, 0.999, 7.557, 2.19),
    2: (5.99582, 21.095, 13.034, 7.177, 5.013, 7.64, 1.534),
    3: (16.0598, 32.932, 1.197, 1.195, 11.52, 7.635, 1.014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 0.0001419, -5.039e-06, 1.1656e-07, -1.4459e-09, 6.937e-12),
    9: (0.0, 3.1502e-05, -4.6522e-06, 1.1052e-07, -1.3514e-09, 6.5108e-12),
    13: (0.0, -1.1778e-05, -1.4823e-07, 3.9038e-09, -1.2515e-10, 5.4754e-13),
    14: (0.0, 1.6142e-05, -9.8514e-08, -4.7755e-09, 2.6274e-11, -2.5866e-13),
    18: (0.0, -0.00044383, 4.0371e-06, 1.3468e-07, -4.6965e-09, 6.9962e-11),
    19: (0.0, -0.00054052, -1.3916e-06, 3.0352e-07, -8.0286e-09, 1.0508e-10),
    20: (0.0, -3.4323e-05, -3.0201e-06, 2.2878e-08, -9.9332e-10, 0.0),
    21: (0.0, 0.00027302, -3.3353e-06, 7.7118e-09, -3.8748e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d21):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (76.358, 1.4, 1.85478),  # 1
        (34.099, 9.961, 1.497),
        (750.873, 0.15, None),
        (35.998, 6.007, 1.83481),
        (128.422, d5, None),  # 5
        (115.893, 0.8, 1.7725),
        (9.6, 6.946, None),
        (-19.203, 0.82, 1.85135),
        (18.055, 0.828, None),
        (28.409, 3.119, 2.00069),  # 10
        (-42.211, d11, None),
        (0.0, d12, None),
        (21.462, 4.5, 1.8061),
        (-69.689, 0.1, None),
        (16.891, 2.11, 2.00069),  # 15
        (9.055, 4.952, 1.497),
        (-35.239, d17, None),
        (-29.799, 0.858, 1.51633),
        (11.466, d19, None),
        (19.994, 4.974, 1.59201),  # 20
        (-11.555, d21, None),
        (-67.886, 0.523, 1.92286),
        (9.332, 3.735, 1.90043),
        (-50.184, 4.825, None),  # 24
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
lens = build(table, epd=epd, angle=43.15)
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
