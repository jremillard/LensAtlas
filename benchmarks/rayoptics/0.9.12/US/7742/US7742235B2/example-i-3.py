"""Zoom lens, 6 elements, 4.75 to 16.6232 mm, f/2.91931 to 6.24411. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.6271, 12.7231, 2.7747, 3.8166, 0.892573),
    2: (2.14066, 5.7209, 9.2104, 2.4377, 0.861889),
    3: (2.66222, 1.356, 17.7817, 0.523, 0.920227),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.04746, 0.000434782, -4.45985e-06, 2.68778e-07, 7.65052e-09, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, 3.0772e-06, -3.30368e-07, 2.55601e-08, -8.95898e-10, 1.24061e-11),
    6: (-0.23668, -0.000353979, 4.71708e-06, -4.41748e-06, 5.97823e-07, 0.0, 0.0),
    11: (0.0, 0.000530285, -4.59845e-05, 6.18884e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.00104619, -5.49066e-05, -1.37954e-07, 3.11468e-08, -1.2956e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (348.71565, 1.0, 1.9),  # 1
        (5.11743, 1.0982, None),
        (8.60483, 1.6, 2.0017),
        (30.84142, d4, None),
        (0.0, 0.35, None),  # 5
        (4.27847, 2.5, 1.80359),
        (-15.61139, 0.4, 1.80518),
        (3.70767, 0.4769, None),
        (16.23107, 1.1441, 1.7725),
        (-16.23107, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-14.0405, d12, None),
        (0.0, 0.78, 1.5168),
        (0.0, d14, None),  # 14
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
lens = build(table, epd=epd, angle=38.2096)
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
