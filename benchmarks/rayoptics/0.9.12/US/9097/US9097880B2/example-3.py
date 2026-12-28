"""US9097880B2/example-3: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16, d20
    1: (18.2, 3.61, 36.77, 23.2, 7.94, 7.51, 0.49279),
    2: (35.31, 5.31, 21.07, 6.4, 7.6, 17.37, 0.523851),
    3: (52.1, 7.0, 14.63, 0.7, 7.29, 27.21, 0.524755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.85663e-06, -6.42586e-09, -1.34037e-11, -2.33517e-13),
    5: (0.0, -6.78016e-05, -2.39198e-06, 9.66286e-09, -2.78029e-09),
    6: (0.0, 6.44369e-07, -2.42536e-06, -1.35785e-07, 0.0),
    11: (0.0, 1.37313e-04, 2.61315e-06, 9.51658e-08, 0.0),
    16: (0.0, -2.87189e-05, 1.45191e-08, -1.30367e-09, 4.1317e-12),
}  # fmt: skip


def rows(d4, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-941.504, 2.1, (1.85135, 40.1)),  # 1
        (16.681, 2.96, None),
        (19.114, 2.9, (1.92286, 20.9)),
        (32.192, d4, None),
        (10.682, 3.6, (1.58313, 59.4)),  # 5
        (-358.259, 0.36, None),
        (25.252, 1.6, (1.48749, 70.2)),
        (129.775, 1.2, (1.80809, 22.8)),
        (16.42, 1.18, None),
        (-55.945, 1.5, (1.55332, 71.7)),  # 10
        (-15.97, 0.99, None),
        (0.0, d12, None),  # 12: stop
        (-22.687, 1.8, (1.80518, 25.4)),
        (-13.868, 1.75, None),
        (-10.179, 1.2, (1.76802, 49.2)),  # 15
        (-35.476, d16, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d20, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
