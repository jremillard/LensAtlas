"""Zoom lens, 13 elements, 14.26 to 99.06 mm, f/3.6 to 5.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d12, d18, d20, d24, d26
    1: (3.96111, 2.249, 26.227, 2.373, 2.805, 13.702, 1.109783),
    2: (7.518, 14.243, 8.973, 4.308, 8.179, 14.289, 1.197581),
    3: (18.0109, 28.562, 2.081, 14.711, 2.115, 13.631, 1.055071),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -5.4651e-06, 1.0123e-07, 9.6859e-09),
    15: (0.0, 8.2055e-05, 1.3694e-07, 9.7214e-09),
    19: (0.0, -0.00011413, -7.1734e-07, 0.0),
    20: (0.0, -0.00011072, -4.8996e-07, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d20, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (45.466, 1.2, 1.8467),  # 1
        (31.613, 5.943, 1.497),
        (250.961, 0.1, None),
        (44.01, 3.874, 1.6968),
        (226.794, d5, None),  # 5
        (-851.489, 0.8, 1.9108),
        (10.873, 4.711, None),
        (-35.933, 0.8, 1.8042),
        (443.298, 0.166, None),
        (20.941, 2.943, 1.9229),  # 10
        (-82.2, 0.8, 1.8348),
        (37.313, d12, None),
        (0.0, 0.1, None),
        (16.355, 4.031, 1.7308),
        (-24.902, 2.084, None),  # 15
        (-24.142, 1.883, 1.9037),
        (13.821, 6.282, 1.497),
        (-11.79, d18, None),
        (-802.917, 4.2, 1.5891),
        (-35.42, d20, None),  # 20
        (-86.192, 0.8, 1.8348),
        (21.05, 3.674, None),
        (44.976, 2.646, 1.673),
        (-88.794, d24, None),
        (0.0, 4.2, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
lens = build(table, epd=epd, angle=37.182)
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
