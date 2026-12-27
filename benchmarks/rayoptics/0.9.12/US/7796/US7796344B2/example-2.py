"""US7796344B2/example-2: zoom lens, 14 elements, 41.56 to 182.131 mm, f/3.71 to 5.8. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d9, d14, d24, d26, d28, d30
    1: (41.5596, 3.70547, 15.5868, 1.42, 14.2808, 9.116, 20.8421, 1.5346, 19.9269, 1.019312),
    2: (88.1623, 4.32493, None, 27.8703, 5.0996, 7.3403, 12.4878, 1.0433, 33.2659, 1.019354),
    3: (182.1306, 5.80463, None, 40.9047, 1.7207, 1.4733, 1.9989, 1.8495, 61.0598, 1.018064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -1.34852e-05, 4.68839e-07, -4.7169e-09, 1.38874e-11),
    26: (0.0, -2.58833e-05, 5.06789e-07, -4.85574e-09, 7.62677e-12),
}  # fmt: skip


def rows(d5, d9, d14, d24, d26, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.0882, 1.2003, (1.84666, 23.8)),  # 1
        (61.1315, 4.9658, (1.497, 81.6)),
        (-233.5587, 0.2, None),
        (47.7502, 3.8353, (1.48749, 70.4)),
        (206.9598, d5, None),  # 5
        (-107.6072, 0.8961, (1.883, 40.8)),
        (21.034, 0.2584, None),
        (24.9222, 2.4962, (1.7847, 26.1)),
        (-228.5365, d9, None),
        (-37.4236, 0.9027, (1.83481, 42.7)),  # 10
        (27.1151, 0.1, None),
        (24.1645, 1.6305, (1.92286, 20.9)),
        (55.1097, 7.1761, None),
        (0.0, d14, None),  # 14: stop
        (-198.7689, 2.1966, (1.497, 81.6)),  # 15
        (-33.2081, 0.1837, None),
        (60.3333, 2.2951, (1.497, 81.6)),
        (-114.4109, 0.1578, None),
        (170.0336, 0.8989, (1.84666, 23.8)),
        (28.3626, 0.2032, None),  # 20
        (29.805, 3.6637, (1.497, 81.6)),
        (-61.7144, 0.1989, None),
        (32.3851, 2.8852, (1.58921, 41)),
        (-215.7867, d24, None),
        (-696.9053, 0.958, (1.691, 54.7)),  # 25
        (18.4842, d26, None),
        (25.4209, 1.6364, (1.84666, 23.8)),
        (41.7067, d28, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d30, None),  # 30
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
