"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.9 to 5.99. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.63893, 13.0728, 2.7689, 4.8633, 0.900613),
    2: (2.23095, 5.4928, 9.0559, 4.1212, 0.881563),
    3: (2.77695, 1.356, 19.5834, 2.4331, 0.896362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.817516, 0.000398608, -9.60784e-07, 7.46777e-07, -5.70138e-08, 1.99697e-09, -2.50606e-11),
    3: (0.0, 0.0001068, 3.36919e-08, -2.50692e-07, 2.0128e-08, -6.80328e-10, 9.19921e-12),
    6: (-0.204713, -0.000284482, -1.66013e-05, 3.34171e-06, -3.68981e-07, 0.0, 0.0),
    12: (0.0, -0.000260772, -2.07614e-05, -1.25482e-06, 0.0, 0.0, 0.0),
    13: (0.0, -4.09335e-05, -2.78087e-05, -1.25441e-06, 2.34071e-08, -1.36035e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.24312, 1.0, 2.0114),  # 1
        (5.30798, 2.35, None),
        (10.04205, 1.6, 2.14),
        (15.15011, d4, None),
        (0.0, 0.35, None),  # 5
        (4.29075, 2.1, 1.80359),
        (11.14632, 0.4, 1.80518),
        (3.80613, 0.4769, None),
        (17.37936, 1.1441, 1.7725),
        (-6.27006, 0.4, 1.84666),  # 10
        (-14.15969, d11, None),
        (34.991, 1.52, 1.66547),
        (-20.70967, d13, None),
        (0.0, 0.78, 1.5168),
        (0.0, d15, None),  # 15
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
lens = build(table, epd=epd, angle=38.1926)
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
