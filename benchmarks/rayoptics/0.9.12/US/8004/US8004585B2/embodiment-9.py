"""US8004585B2/embodiment-9: zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.32. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d19, d25
    1: (14.3999, 3.60603, 40.5114, 0.5, 3.2373, 10.9135, 5.1918, 25.095315),
    2: (25.1622, 4.55238, None, 11.2352, 3.3918, 6.1013, 2.6745, 31.532484),
    3: (43.9705, 5.32062, None, 22.4826, 4.1968, 2.5999, 2.0, 38.417723),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -6.87649e-05, 1.14968e-07, -4.14869e-09),
}  # fmt: skip


def rows(d4, d10, d12, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.5735, 1.2, (1.84666, 23.8)),  # 1
        (24.3909, 0.01, (1.56732, 42.8)),
        (24.3909, 8.2125, (1.72916, 54.7)),
        (112.4975, d4, None),
        (29.4623, 0.7, (1.883, 40.8)),  # 5
        (8.553, 3.9078, None),
        (49.0816, 0.7, (1.8042, 46.5)),
        (14.9017, 0.1502, None),
        (11.2282, 2.6686, (1.88627, 20.9)),
        (38.1757, d10, None),  # 10
        (-21.5774, 0.8, (1.8042, 46.5)),
        (-208.5869, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (38.6238, 2.5533, (1.65741, 58.1)),
        (-8.4683, 0.01, (1.56732, 42.8)),  # 15
        (-8.4683, 0.7, (1.81573, 36.6)),
        (-20.6478, 2.0, None),
        (-49.3702, 0.8, (1.72916, 54.7)),
        (-275.2812, d19, None),
        (72.1545, 2.176, (1.73185, 54.3)),  # 20
        (-31.3214, 0.1501, None),
        (16.938, 4.3226, (1.48749, 70.4)),
        (-23.2245, 0.1, None),
        (56.1128, 0.8, (1.8173, 35.6)),
        (12.1813, d25, None),  # 25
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
