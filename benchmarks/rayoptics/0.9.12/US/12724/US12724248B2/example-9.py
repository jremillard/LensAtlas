"""Zoom lens, 20 elements, 72.1 to 193.99 mm, f/2.91 to 2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d7, d10, d12, d26, d30, d32, d38
    1: (24.7766, 2.0, 19.8455, 34.6173, 24.1171, 8.4098, 12.7819, 4.8535, 1.001261),
    2: (40.8339, 36.4744, 13.2866, 15.4078, 15.413, 6.7494, 11.8574, 7.4388, 1.000396),
    3: (66.4349, 68.1324, 7.3989, 1.0, 4.0495, 3.0, 19.9307, 3.1082, 1.00726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    14: (0.0, -2.25179e-06, -1.59938e-09, -1.75765e-12, -1.07944e-15, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, -2.31244e-06, 2.54535e-08, -4.67936e-10, 5.59227e-12, -4.27844e-14, 2.06535e-16, -6.05297e-19, 9.78144e-22, -6.64836e-25),
    25: (4.89993, -6.50791e-06, 7.90541e-09, -6.74929e-11, 2.228e-13, -3.40005e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-0.23687, 9.81903e-07, 4.60125e-09, -4.80557e-11, 1.725e-13, -2.72466e-16, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d7, d10, d12, d26, d30, d32, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (187.98, 2.0, 1.7859),  # 1
        (94.6616, 8.1932, 1.437),
        (-919.8502, 0.15, None),
        (83.2321, 8.4267, 1.437),
        (-6249.7235, d5, None),  # 5
        (194.9554, 1.5, 1.437),
        (39.881, d7, None),
        (-89.0379, 1.1, 1.55032),
        (57.2432, 2.3365, 1.85883),
        (106.5123, d10, None),  # 10
        (47.8952, 2.4851, 1.8707),
        (76.7883, d12, None),
        (0.0, 1.2, None),
        (61.8479, 3.1839, 1.8061),
        (137.8128, 0.15, None),  # 15
        (62.3801, 1.05, 1.8061),
        (30.1993, 7.2818, 1.437),
        (-386.7306, 2.418, None),
        (-89.5339, 2.2295, 1.80809),
        (-52.4623, 1.69, 1.6935),  # 20
        (76.1446, 1.0, None),
        (48.4878, 8.0389, 1.437),
        (-43.5994, 1.05, 1.85451),
        (-571.7137, 0.9023, None),
        (66.6207, 7.6445, 1.7645),  # 25
        (-44.9262, d26, None),
        (-341.2854, 1.86, 1.86966),
        (-100.167, 1.4619, None),
        (-215.1811, 0.8, 1.755),
        (31.8982, d30, None),  # 30
        (59.9265, 5.4081, 1.651),
        (-108.3618, d32, None),
        (105.5837, 1.0, 1.437),
        (47.9091, 6.3338, None),
        (-44.798, 1.0, 1.497),  # 35
        (-15833.3658, 29.9808, None),
        (0.0, 2.5, 1.5168),
        (0.0, d38, None),  # 38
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
lens = build(table, epd=epd, angle=16.42)
out["ih"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
