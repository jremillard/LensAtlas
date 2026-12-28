"""US9581794B2/table-1: zoom lens, 10 elements, 5.44 to 62.73 mm, f/2.9 to 6.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (5.44, 2.9, 40.54, 1.0, 21.08, 5.03, 4.94, 1.147998),
    2: (19.1, 4.26, 13.61, 12.08, 6.42, 8.09, 11.94, 1.149997),
    3: (62.73, 6.15, 4.17, 24.49, 1.42, 24.57, 11.68, 1.146676),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -3.61448e-03, 8.47569e-05, 2.71025e-06, -1.4672e-07, 1.72652e-09),
    8: (0.0, -4.60675e-03, 1.26269e-04, -7.63689e-07, -4.14066e-08, 0.0),
    17: (0.0, -4.60928e-05, -1.92458e-05, -5.34394e-05, 1.19607e-05, -9.45659e-07),
    18: (0.0, 9.93073e-04, -4.00682e-05, -4.48547e-05, 1.15048e-05, -1.03925e-06),
    19: (0.0, -4.55437e-05, -9.46827e-05, 3.61419e-06, -1.94645e-08, -1.20756e-09),
    20: (0.0, -1.42966e-07, -1.00837e-04, 4.60042e-06, -8.0725e-08, 1.82643e-10),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.54, 1.0, (2.001, 29.13)),  # 1
        (18.836, 0.25, None),
        (19.626, 3.9, (1.618, 63.39)),
        (-199.208, d4, None),
        (-51.485, 0.7, (1.83481, 42.72)),  # 5
        (6.892, 2.42, None),
        (10.121, 0.8, (1.54358, 55.71)),
        (5.958, 0.27, None),
        (13.561, 1.58, (1.94594, 17.98)),
        (44.529, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (7.966, 1.39, (1.72916, 54.67)),
        (17.087, 0.1, None),
        (5.946, 2.7, (1.618, 63.39)),
        (11.642, 0.63, (2.001, 29.13)),  # 15
        (3.909, 0.19, None),
        (4.3, 1.26, (1.54358, 55.71)),
        (29.697, d18, None),
        (53.076, 2.12, (1.54358, 55.71)),
        (-26.921, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d22, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
