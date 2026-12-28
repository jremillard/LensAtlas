"""US9857574B2/example-1: zoom lens, 14 elements, 9.51 to 87.308 mm, f/2.9 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27
    1: (9.5097, 2.90471, 40.8826, 0.5015, 20.7675, 4.7784, 4.1728, 7.1259, 2.065546),
    2: (28.0168, 4.80173, 15.6929, 11.5963, 8.3323, 8.5798, 14.9487, 5.7793, 1.958342),
    3: (87.3078, 6.10408, 5.1704, 29.2345, 1.0, 12.3147, 19.9389, 2.0, 1.918094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.25804e-04, 2.82238e-06, -2.81354e-08, 1.06612e-10, 0.0),
    8: (-0.546578, -5.63319e-05, 2.25147e-06, 3.15569e-08, -2.55976e-10, 0.0),
    14: (0.0, 4.28071e-05, -1.7146e-06, 5.32445e-08, -3.89528e-10, -7.9067e-11),
    15: (0.0, 7.40739e-05, -3.69028e-06, 1.41914e-07, -5.2102e-09, -6.94641e-12),
    21: (0.0, 2.19811e-04, 6.26671e-06, -8.58453e-08, 6.49432e-09, 0.0),
    22: (0.0, 1.52958e-04, 9.10146e-06, -4.35054e-07, 5.54444e-09, 0.0),
    23: (0.0, 2.05639e-04, 9.7373e-06, -4.22024e-07, 4.83065e-09, 0.0),
    24: (0.0, -5.18519e-05, 3.42646e-07, 5.81837e-09, 1.99132e-11, 0.0),
    25: (0.0, -1.1485e-05, -3.8095e-07, 7.85323e-09, 3.85709e-11, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.0575, 0.75, (1.92286, 20.9)),  # 1
        (38.3168, 0.005, (1.56732, 42.8)),
        (38.3168, 2.4613, (1.59282, 68.6)),
        (171.9369, 0.15, None),
        (36.5698, 2.2995, (1.6968, 55.5)),  # 5
        (128.8373, d6, None),
        (128.8587, 0.7, (1.80748, 40.8)),
        (9.0421, 4.3524, None),
        (-18.4787, 0.5, (1.7433, 49.2)),
        (89.0282, 0.15, None),  # 10
        (25.9411, 1.5332, (1.94595, 18)),
        (-261.5227, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (11.6854, 1.872, (1.80748, 40.8)),
        (59.5806, 0.4773, None),  # 15
        (9.3346, 2.077, (1.497, 81.6)),
        (100.38, 0.005, (1.56732, 42.8)),
        (100.38, 0.5002, (1.80518, 25.5)),
        (9.2545, 1.3082, None),
        (27.3595, 1.2432, (1.58575, 59.5)),  # 20
        (-34.6314, d21, None),
        (194.3572, 0.6, (1.80545, 40.9)),
        (21.9219, d23, None),
        (1120.2684, 3.0545, (1.5338, 55.6)),
        (-18.3152, d25, None),  # 25
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d27, None),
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
