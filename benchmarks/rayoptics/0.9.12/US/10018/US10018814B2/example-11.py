"""US10018814B2/example-11: zoom lens, 16 elements, 16.48 to 58.2 mm, f/2.88 to 4.12. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d22, d30
    1: (16.48, 2.88, 40.8, 1.0, 18.408, 3.0, 2.759, 1.7, 13.054),
    2: (34.55, 4.0, None, 13.61, 5.666, 4.809, 5.833, 1.633, 22.464),
    3: (58.2, 4.12, None, 25.0, 0.8, 11.304, 6.177, 1.5, 28.774),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.77765e-05, 3.44287e-07, -6.22102e-10, -1.57242e-11),
    7: (0.0, -6.99357e-05, 4.62841e-07, -2.7406e-09, 0.0),
    10: (0.0, -2.68855e-05, -4.61691e-08, 5.50569e-11, -1.70214e-12),
    16: (0.0, 1.11787e-05, 5.00773e-08, 1.88833e-10, -7.71465e-15),
    21: (0.0, -5.10052e-05, -6.0211e-07, 6.11612e-09, -6.10307e-11),
    22: (0.0, -6.30677e-05, -4.65571e-07, 4.57749e-09, -4.89754e-11),
    24: (0.0, -1.61208e-06, -1.18039e-07, 4.93252e-10, 5.31842e-13),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.30855, 1.5, (1.94594, 18)),  # 1
        (37.33284, 7.071, (1.804, 46.6)),
        (216.54215, d3, None),
        (61.38788, 1.0, (1.804, 46.6)),
        (11.65182, 9.233, None),  # 5
        (-32.14862, 1.0, (1.72903, 54)),
        (74.53588, 1.024, None),
        (60.50694, 2.193, (1.94594, 18)),
        (-258.79475, d9, None),
        (46.01441, 3.2, (1.72903, 54)),  # 10
        (-56.40981, 1.8, None),
        (0.0, 1.5, None),  # 12: stop
        (29.53961, 2.255, (1.5186, 69.9)),
        (62.01786, 1.0, (1.78472, 25.6)),
        (28.20544, 1.2, None),  # 15
        (55.69244, 0.9, (1.72903, 54)),
        (15.23446, 7.773, (1.49782, 82.6)),
        (-19.05606, d18, None),
        (36.98318, 1.625, (1.49782, 82.6)),
        (105.10268, d20, None),  # 20
        (43.20902, 2.199, (1.55332, 71.7)),
        (1751.4052, d22, None),
        (-171.60024, 1.0, (1.8208, 42.7)),
        (17.59425, 2.4, None),
        (26.33835, 2.542, (1.48749, 70.3)),  # 25
        (72.49985, 3.966, None),
        (25.1267, 4.2, (1.48749, 70.3)),
        (221.49212, 0.92, None),
        (-248.05584, 0.9, (1.71736, 29.6)),
        (676.75372, d30, None),  # 30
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
