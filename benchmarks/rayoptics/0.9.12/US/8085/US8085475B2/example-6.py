"""US8085475B2/example-6: zoom lens, 16 elements, 7.1 to 13.8 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d13, d23, d28
    1: (7.1, 4.12083, 59.2702, 19.1587, 5.5, 1.5722, 19.165695),
    2: (9.7001, 4.12002, None, 9.3837, 5.1916, 5.5618, 20.014678),
    3: (13.8001, 4.12038, None, 3.0374, 1.35, 7.7612, 24.612473),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, 3.85974e-05, -5.79936e-08, -1.32058e-11, 1.06809e-12, -2.06927e-15),
    8: (-1.0, 1.93728e-06, -3.18981e-07, 1.51649e-09, 8.06356e-13, -1.02174e-13),
    11: (-1.0, -1.75155e-05, -2.03856e-07, 7.42728e-09, 0.0, 0.0),
    28: (-1.0, 4.70983e-05, 3.70787e-07, -1.10328e-08, 2.06027e-10, -1.42704e-12),
}  # fmt: skip


def rows(d10, d13, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.261, 2.0, (1.8042, 46.5)),  # 1
        (19.236, 7.0529, None),
        (43.3324, 2.0, (1.8047, 41)),
        (17.3519, 4.411, None),
        (30.059, 1.0, (1.8042, 46.5)),  # 5
        (11.7051, 7.3765, None),
        (-36.0187, 1.5, (1.60602, 57.4)),
        (-132.9595, 0.2, None),
        (26.6314, 2.3162, (1.92286, 20.9)),
        (57.6056, d10, None),  # 10
        (50.1633, 1.5552, (1.684, 31.3)),
        (-748.5727, 4.2208, None),
        (0.0, d13, None),  # 13: stop
        (21.6273, 2.9653, (1.5592, 53.9)),
        (-13.5882, 0.7, (1.8061, 33.3)),  # 15
        (21.6025, 2.4111, (1.84666, 23.8)),
        (-29.875, 0.15, None),
        (36.4653, 1.9548, (1.497, 81.6)),
        (-40.3941, 0.7, (1.8061, 33.3)),
        (11.7598, 3.6188, (1.497, 81.6)),  # 20
        (-50.5428, 0.6872, None),
        (-137.6594, 1.8128, (1.58913, 61.3)),
        (-31.5495, d23, None),
        (-52.4727, 0.7, (1.7552, 27.5)),
        (75.521, 3.3687, (1.56384, 60.8)),  # 25
        (-18.57, 0.15, None),
        (106.0539, 1.2, (1.8047, 41)),
        (43.2176, d28, None),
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
