"""US10606047B2/example-1: zoom lens, 18 elements, 16.4 to 34 mm, f/2.84 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d32
    1: (16.4, 2.84, 53.9, 25.6, 3.0, 12.0, 27.56),
    2: (23.5, 2.89, None, 11.753, 11.057, 6.595, 34.986),
    3: (34.0, 2.9, None, 2.0, 14.758, 1.2, 50.202),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.39893e-06, -3.02265e-09, -3.9849e-12, 7.49728e-15),
    2: (-1.0, 1.03248e-05, -2.60887e-09, 1.01418e-10, -3.52377e-13),
    3: (0.0, -2.78891e-06, 8.09697e-10, 3.72105e-11, -1.98773e-13),
    24: (0.0, -1.69763e-06, -2.10001e-10, 9.14225e-12, -1.74272e-14),
    32: (0.0, 1.63396e-05, 8.5571e-09, 1.48907e-11, 9.87697e-15),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.63094, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 12.038, None),
        (-163.31283, 1.7, (1.7669, 46.9)),
        (106.92575, 2.42, None),
        (-163.11816, 1.7, (1.497, 81.7)),  # 5
        (54.83939, 1.2, None),
        (48.77184, 5.134, (1.7552, 27.6)),
        (-212.53934, d8, None),
        (45.70675, 3.974, (1.64769, 33.7)),
        (-288.07145, 0.1, None),  # 10
        (48.60693, 1.0, (1.84666, 23.8)),
        (19.56306, 4.835, (1.60342, 38)),
        (60.48377, 5.686, None),
        (50.4832, 5.971, (1.497, 81.7)),
        (-36.76255, 1.4, (1.84666, 23.8)),  # 15
        (-56.36078, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-44.67424, 1.3, (1.90366, 31.3)),
        (136.86704, 0.1, None),
        (78.75412, 3.763, (1.84666, 23.8)),  # 20
        (-61.79495, 2.0, None),
        (-66.55193, 1.3, (1.804, 46.6)),
        (33.85946, 3.577, (1.80518, 25.4)),
        (166.11512, d24, None),
        (32.35576, 7.398, (1.497, 81.7)),  # 25
        (-47.64507, 0.1, None),
        (44.76173, 8.068, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (112.8798, 0.5, None),
        (62.06564, 6.433, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (1756.27, d32, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
