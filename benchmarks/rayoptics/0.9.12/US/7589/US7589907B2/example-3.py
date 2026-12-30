"""Zoom lens, 7 elements, 4.25 to 11.68 mm, f/3.65 to 6.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d6, d13, d17
    1: (1.16438, 3.541, 3.079, 0.3, 0.499518),
    2: (1.52254, 3.208, 0.872, 2.84, 0.497091),
    3: (1.88691, 1.003, 0.3, 5.617, 0.494871),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0133, -0.0012798913, -7.5209648e-05, 2.4254458e-07, 0.0, 0.0, 0.0),
    3: (0.0, -0.034356379, 0.0022880738, 0.00012895678, -1.3520398e-05, 0.0, 0.0),
    4: (0.0, -0.043903874, 0.0054327089, -0.00046233961, 2.9832492e-05, 0.0, 0.0),
    8: (0.0, 0.0016219018, 0.00088195398, 0.0011595472, -0.00034777101, 5.4633427e-05, -1.0540766e-09),
    9: (0.0, 0.025566404, 0.010175963, -0.0027771762, 0.0032488816, 2.5040585e-13, -4.2149118e-15),
    12: (0.0, -0.006902748, 0.0003256324, 1.5715609e-05, -1.2079017e-05, -2.1238401e-08, 0.0),
    13: (0.0, -0.0090047801, 0.00045663126, -3.9476184e-05, -8.3190524e-07, -2.4490316e-07, 0.0),
    14: (0.0, 0.0019032711, -0.0023941253, 0.00011284297, 0.0, 0.0, 0.0),
    15: (0.0, 0.011502774, -0.0030580723, 0.00017547531, -3.167662e-06, 4.3843534e-08, -1.6249613e-09),
}  # fmt: skip


def rows(d2, d6, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (11.022, 0.6, 1.7725),  # 1
        (5.166, d2, None),
        (5.362, 0.577, 1.85135),
        (2.885, 0.1, None),
        (4.286, 1.022, 1.94595),  # 5
        (5.156, d6, None),
        (0.0, 0.0, None),
        (2.305, 1.729, 1.66547),
        (-14.982, 0.532, None),
        (21.491, 0.4, 1.92286),  # 10
        (4.186, 2.783, None),
        (11.888, 1.114, 1.80486),
        (65.209, d13, None),
        (11.611, 0.7, 1.6028),
        (11.507, 0.323, None),  # 15
        (0.0, 0.5, 1.5168),
        (0.0, d17, None),  # 17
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
lens = build(table, epd=epd, angle=39.165)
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
