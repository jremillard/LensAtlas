"""US8018659B2/example-10: zoom lens, 12 elements, 6.051 to 29.96 mm, f/3.1 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d18, d20
    1: (6.05071, 3.0985, 36.8, 0.59941, 9.92807, 9.2397, 3.05832, 5.22463),
    2: (13.53489, 4.1877, 16.0, 5.39336, 5.13508, 5.0572, 7.23901, 5.22595),
    3: (29.95978, 5.9, 7.2, 9.12734, 1.40013, 1.19996, 14.82278, 1.4999),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0656, -2.0793e-05, -2.2718e-07, -1.497e-08),
    6: (0.0281, -1.6543e-05, -1.9504e-06, 4.1524e-08),
    7: (-0.0404, 3.7765e-05, 2.1488e-07, -3.4001e-08),
    9: (-0.9588, 1.4918e-04, 3.3691e-06, 2.7367e-07),
    14: (-0.6078, -7.2844e-05, 4.9099e-06, 5.9322e-08),
    15: (-0.1929, 7.6881e-05, 7.5157e-06, -1.3516e-08),
    19: (0.0285, -2.5544e-04, 1.4559e-05, -6.7788e-07),
    21: (0.2758, 1.601e-04, -2.5583e-05, 9.6944e-07),
}  # fmt: skip


def rows(d7, d12, d13, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.6078, 1.0, (2.14352, 17.77)),  # 1
        (13.3707, 2.8, None),
        (0.0, 10.8, (1.8061, 40.92)),
        (0.0, 0.2, None),
        (18.8067, 2.8, (1.883, 40.76)),  # 5
        (-17.614, 0.1, (1.63494, 23.22)),
        (-36.1413, d7, None),
        (85.6702, 0.5, (1.83481, 42.71)),
        (10.5788, 1.5, None),
        (-13.5398, 0.5, (1.8061, 40.92)),  # 10
        (14.0475, 1.4, (1.94595, 17.98)),
        (-98.7614, d12, None),
        (0.0, d13, None),  # 13: stop
        (8.0967, 2.5, (1.83481, 42.71)),
        (-33.6397, 0.15, None),  # 15
        (9.2703, 1.6, (1.6968, 55.53)),
        (-180.4104, 0.5, (2.00069, 25.46)),
        (5.4518, d18, None),
        (9.3913, 1.6, (1.5254, 56.25)),
        (36.3345, d20, None),  # 20
        (-15.8203, 0.6, (2.14352, 17.77)),
        (26.9859, 2.2, (1.48749, 70.23)),
        (-7.5455, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.7999, None),  # 25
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
