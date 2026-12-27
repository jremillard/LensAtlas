"""US8325425B2/table-27: zoom lens, 8 elements, 6.119 to 39.952 mm, f/3.12 to 5.46. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.1187, 3.12003, 34.8394, 0.6, 15.729, 2.2919, 5.3284, 0.501071),
    2: (12.9818, 3.77592, None, 4.1205, 4.5669, 3.2444, 7.8978, 0.537118),
    3: (39.9518, 5.46453, None, 15.515, 1.0, 15.6615, 1.7755, 0.50593),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 7.16481e-05, -9.20654e-07, 9.31422e-09, -1.08989e-11),
    5: (-1.96424, 1.20304e-03, -7.06323e-06, 1.22887e-07, 1.45469e-09),
    9: (-0.449892, 1.71358e-04, 2.95164e-05, -5.81944e-06, 6.34879e-07),
    14: (0.0, 3.68685e-05, 7.2426e-06, -3.15541e-07, 5.13901e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.56187, 0.8, (1.92286, 20.9)),  # 1
        (14.8127, 3.2, (1.72916, 54.7)),
        (158.733, d3, None),
        (-59.17839, 1.1, (1.85976, 40.6)),
        (5.51137, 1.1316, None),  # 5
        (7.62681, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.20287, 2.5, (1.85135, 40.1)),
        (9.49076, 0.4, (1.92286, 20.9)),  # 10
        (3.47256, 0.5, None),
        (9.45232, 1.5, (1.7725, 49.6)),
        (-630.0797, d13, None),
        (12.45881, 1.8, (1.62299, 58.1)),
        (-53.07139, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
