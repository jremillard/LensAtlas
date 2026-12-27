"""US8379114B2/embodiment-5: zoom lens, 13 elements, 4.649 to 70.5 mm, f/3.39 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d25
    1: (4.6485, 3.38965, 42.2782, 0.3, 18.9958, 2.4533, 6.477, 0.478711),
    2: (18.5973, 5.06465, None, 11.6054, 5.591, 10.9617, 4.8085, 0.517355),
    3: (70.5004, 6.10061, None, 23.51, 0.9017, 12.4382, 9.8349, 0.46292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.72513e-04, 6.87473e-06, -9.75804e-08, -1.15455e-10, 0.0),
    8: (0.0, -2.93125e-04, -1.17933e-05, 1.18518e-06, -3.01318e-08, 0.0),
    14: (0.0, -3.63811e-04, -1.60178e-05, 7.88634e-08, -4.79116e-08, 0.0),
    19: (0.0, 1.84153e-03, 7.85211e-05, 2.94963e-07, 4.92755e-07, 0.0),
    21: (0.0, 5.84721e-06, 1.04792e-05, -1.02352e-06, 3.69061e-08, 0.0),
    22: (0.0, -4.66373e-04, 3.73697e-05, -2.11059e-06, 7.56353e-08, -1.97886e-09),
    23: (0.0, -8.17898e-04, 4.11654e-05, -1.45941e-06, -2.94317e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.4488, 0.75, (1.84666, 23.8)),  # 1
        (32.0308, 0.01, (1.56732, 42.8)),
        (32.0308, 2.6958, (1.497, 81.6)),
        (-97.4045, 0.15, None),
        (23.5118, 1.5214, (1.72916, 54.7)),  # 5
        (51.1292, d6, None),
        (29.6864, 0.3, (1.84973, 40.6)),
        (5.3417, 3.7713, None),
        (-8.0411, 0.3, (1.713, 53.9)),
        (-1265.8373, 0.15, None),  # 10
        (25.7744, 1.1989, (1.94595, 18)),
        (-39.4419, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (5.0826, 3.0178, (1.51845, 70)),
        (-16.9264, 0.3741, None),  # 15
        (56.2589, 1.3676, (1.6968, 55.5)),
        (-8.6829, 0.01, (1.56732, 42.8)),
        (-8.6829, 0.4, (1.684, 31.3)),
        (12.0996, d19, None),
        (24.9543, 0.5, (1.84973, 40.6)),  # 20
        (10.3306, d21, None),
        (9.8052, 2.0525, (1.51845, 70)),
        (148.408, 2.176, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
