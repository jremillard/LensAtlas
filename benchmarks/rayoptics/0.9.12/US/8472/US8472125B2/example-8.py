"""Zoom lens, 5 elements, 3.469 to 9.482 mm, f/2.88 to 5.06. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d7, d11
    1: (1.20451, 4.945, 0.45, 0.308),
    2: (1.59787, 1.954, 0.766, 2.961),
    3: (1.87317, 0.644, 1.39, 3.636),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00406344, -0.000177768, -5.00332e-06, 3.96545e-07),
    2: (0.0, 0.00467428, -0.000187404, 0.000219124, -4.92291e-05),
    3: (0.0, -0.00152289, 0.000142892, -5.51317e-05, -1.82257e-05),
    4: (0.0, 0.0034927, 5.8806e-05, -0.000365148, 4.01074e-05),
    6: (0.0, -0.0095499, -0.0182411, 0.0111116, -0.00545217),
    7: (0.0, -0.010804, -0.0058541, 0.00226914, -0.000834719),
    8: (0.0, -0.0170307, 0.0119198, -0.0013432, -0.000305345),
    9: (0.0, -0.00503318, 0.00886177, -0.00198253, 0.000132628),
    10: (0.0, -0.00117859, 0.000103235, -6.24704e-06, -2.70616e-08),
    11: (0.0, -0.000619518, -4.56551e-05, 6.41247e-06, -5.35658e-07),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (31.0357, 0.7, 1.74329),  # 1
        (2.65, d2, None),
        (3.0069, 1.7119, 1.58912),
        (-14.269, 0.9102, None),
        (0.0, 0.3884, None),  # 5
        (15.1698, 1.4435, 1.59201),
        (-2.8072, d7, None),
        (-2.5624, 0.6, 1.82114),
        (43.7239, 2.1862, None),
        (13.3396, 1.4254, 1.82114),  # 10
        (-46.2959, d11, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=47.295)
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
