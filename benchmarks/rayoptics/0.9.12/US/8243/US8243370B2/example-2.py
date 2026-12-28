"""US8243370B2/example-2: zoom lens, 7 elements, 6.18 to 21.84 mm, f/2.06 to 5.05. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.18, 2.06, 33.39, 17.03, 4.29, 3.48),
    2: (14.0, 3.66, 18.29, 5.13, 14.31, 3.46),
    3: (21.84, 5.05, 11.96, 1.76, 24.33, 3.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.25186e-04, 2.51878e-06, -1.5064e-08, -4.033e-11),
    2: (-2.25189, 5.48165e-04, -8.14113e-06, 2.62368e-07, -3.31116e-09),
    7: (-0.106452, -6.30887e-05, 7.32454e-07, 9.99854e-09, 3.43511e-09),
    8: (2335.96, 7.60935e-05, 8.95825e-07, 1.71344e-07, -2.35377e-09),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.4, (1.84954, 40.1)),  # 1
        (6.548, 2.68, None),
        (12.502, 1.9, (1.94595, 18)),
        (25.149, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.4, None),
        (7.948, 2.7, (1.7433, 49.3)),
        (234.393, 0.2, None),
        (6.765, 1.95, (1.51633, 64.1)),
        (48.513, 0.6, (1.80518, 25.4)),  # 10
        (4.664, 3.15, None),
        (14.433, 1.65, (1.71999, 50.2)),
        (453.833, 0.35, None),
        (0.0, d14, None),
        (15.848, 2.0, (1.48749, 70.2)),  # 15
        (-369.084, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.6, None),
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
