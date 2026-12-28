"""US8023197B2/example-2: zoom lens, 11 elements, 6.9 to 65.89 mm, f/3.09 to 5.18. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d20, d23, d28
    1: (6.9, 3.09, 29.3, 0.94, 9.73, 15.65, 11.29, 7.06, 0.154857),
    2: (21.71, 3.83, 10.1, 6.59, 4.08, 5.24, 19.16, 9.55, 0.154876),
    3: (65.89, 5.18, 3.4, 10.48, 0.3, 0.5, 30.98, 2.48, 0.120608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.721881, 1.01923e-05, 1.60897e-06, -6.61072e-08, 1.24904e-09),
    15: (-0.363771, -5.74951e-05, -4.44172e-07, -1.35331e-08, 0.0),
    16: (0.0, -3.49402e-06, -4.40871e-07, -1.94332e-08, 0.0),
    21: (0.368775, 1.59968e-05, -1.203e-07, 2.86299e-09, -3.14804e-12),
}  # fmt: skip


def rows(d5, d11, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.609, 1.2, (1.84666, 23.8)),  # 1
        (18.687, 5.16, (1.5924, 68.3)),
        (3414.89, 0.05, None),
        (19.84, 3.2, (1.7725, 49.6)),
        (101.248, d5, None),  # 5
        (-243.064, 0.7, (1.883, 40.8)),
        (7.397, 3.42, None),
        (-17.791, 0.7, (1.7725, 49.6)),
        (25.431, 0.05, None),
        (16.268, 2.04, (1.92286, 18.9)),  # 10
        (-258.652, d11, None),
        (0.0, 8.5, (1.834, 37.2)),
        (0.0, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (10.373, 3.76, (1.6935, 53.2)),  # 15
        (-86.327, 1.74, None),
        (50.499, 0.7, (1.76182, 26.5)),
        (9.01, 0.52, None),
        (31.821, 1.77, (1.61272, 58.7)),
        (-35.124, d20, None),  # 20
        (16.819, 2.56, (1.6968, 55.5)),
        (-32.496, 0.6, (1.84666, 23.8)),
        (-725.734, d23, None),
        (0.0, 0.31, (1.54427, 70.6)),
        (0.0, 0.5, (1.494, 75)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, d28, None),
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
