"""US8605365B2/table-1: zoom lens, 8 elements, 2.7 to 7.95 mm, f/1.34 to 2.23. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.7, 1.34, 64.6, 17.854, 9.127, 5.308378),
    2: (7.95, 2.23, 21.5, 2.641, 1.46, 12.975834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.635e-04, -1.173e-06, -1.748e-08, 4.079e-09),
    12: (0.0, 3.33e-04, 3.415e-06, -2.685e-07, 1.372e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.143, 1.0, (1.7725, 49.6)),  # 1
        (10.087, 3.644, None),
        (31.282, 0.9, (1.801, 35)),
        (7.753, 5.174, None),
        (-15.674, 1.143, (1.48749, 70.2)),  # 5
        (14.423, 2.79, (1.84666, 23.8)),
        (-590.171, d7, None),
        (0.0, d8, None),  # 8: stop
        (8.751, 3.3, (1.618, 63.4)),
        (17.702, 0.3, None),  # 10
        (12.445, 3.5, (1.58636, 60.9)),
        (-17.936, 0.5, None),
        (-96.517, 0.9, (1.7552, 27.5)),
        (6.544, 5.0, (1.48749, 70.2)),
        (-13.706, 1.0, None),  # 15
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
