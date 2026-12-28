"""US9274326B2/embodiment-10: zoom lens, 9 elements, 3.4 to 18.83 mm, f/2.57 to 7.23. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16, d20
    1: (3.3998, 2.57456, 64.4222, 11.9692, 2.3, 1.6, 0.5, 0.487836),
    2: (7.9973, 3.94536, 26.9312, 3.8733, 3.7051, 4.754, 0.1208, 0.518948),
    3: (18.8304, 7.22984, 11.6654, 0.5, 4.5, 13.7692, 0.1, 0.444945),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.41446e-03, 2.42374e-04, -6.91185e-06, 7.09336e-08, 0.0, 0.0, 0.0),
    4: (0.0, -2.98265e-03, 2.26192e-04, -4.06884e-06, -9.20861e-09, 0.0, 0.0, 0.0),
    5: (0.0, -1.60318e-04, 6.93122e-05, -6.07853e-06, 4.28211e-07, -3.03173e-08, 1.13058e-09, -1.50921e-11),
    6: (0.0, -4.83725e-04, 1.09967e-04, -8.30018e-06, 1.83569e-07, -2.07628e-10, 0.0, 0.0),
    11: (0.0, -7.45206e-03, -1.91587e-03, -3.69489e-04, 7.79199e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -4.50078e-03, -2.4152e-03, -7.75872e-04, 5.69121e-05, 0.0, 0.0, 0.0),
    13: (0.0, -1.26864e-02, 1.58808e-03, -1.50148e-04, 9.54297e-06, 0.0, 0.0, 0.0),
    14: (0.0, -1.43538e-02, 1.7368e-03, -1.70727e-04, 9.50247e-06, 0.0, 0.0, 0.0),
    15: (0.0, -5.69331e-04, 2.82817e-05, -3.67676e-07, -8.31204e-09, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.0499, 0.3, (1.883, 40.8)),  # 1
        (6.3471, 3.5786, None),
        (49.9866, 0.3, (1.8047, 41)),
        (7.4881, 0.589, None),
        (8.1339, 1.3313, (2.102, 16.8)),  # 5
        (13.3848, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (3.5657, 2.8203, (1.5168, 64.2)),
        (-5.9889, 0.4, (2.00272, 19.3)),
        (-11.5969, 0.15, None),  # 10
        (2.7564, 0.6465, (1.52996, 55.8)),
        (2.2877, d12, None),
        (7.6077, 0.6, (1.52996, 55.8)),
        (5.0412, d14, None),
        (58.5891, 1.209, (1.8047, 41)),  # 15
        (-17.5875, d16, None),
        (-24.0272, 0.5, (1.52996, 55.8)),
        (-50.0, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),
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
