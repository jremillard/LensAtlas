"""US12461350B2/example-6: zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.11 to 4.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d19, d21, d23
    1: (14.42, 4.112, 57.894, 32.7, 3.3, 2.0, 8.629, 14.999489),
    2: (20.0, 4.109, None, 15.803, 3.278, 2.984, 4.993, 23.316874),
    3: (29.1, 4.103, None, 1.5, 3.381, 4.722, 3.918, 30.781899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 4.53e-08, 2.82e-08, -1.17e-10, 1.3e-13, 0.0),
    4: (-1.0, 2.73e-05, -2.5e-08, 4.4e-10, -1.16e-12, 2.22e-15),
    17: (0.0, 5.55e-05, 1.14e-07, 2.67e-09, -2.49e-11, 0.0),
    23: (0.0, 3.06e-05, 2.73e-08, -4.72e-11, 7.08e-13, 0.0),
}  # fmt: skip


def rows(d8, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.9442, 3.0, (1.6937, 53.32)),  # 1
        (15.8849, 5.141, None),
        (30.8741, 2.9, (1.6937, 53.32)),
        (22.7553, 12.325, None),
        (-38.9239, 1.9, (1.49782, 82.57)),  # 5
        (42.3247, 0.1, None),
        (48.8462, 6.06, (1.67133, 40.29)),
        (-65.3473, d8, None),
        (20.482, 4.147, (1.63054, 58.44)),
        (153.843, 2.64, None),  # 10
        (18.2921, 1.2, (1.883, 40.66)),
        (9.0271, 4.552, (1.52806, 60.56)),
        (142.1126, 2.5, None),
        (0.0, d14, None),  # 14: stop
        (-566.9709, 1.1, (1.816, 46.59)),  # 15
        (15.5095, 3.515, (1.49782, 82.57)),
        (-499.1588, 0.815, None),
        (32.5606, 6.07, (1.49782, 82.57)),
        (-13.3024, d19, None),
        (-20.219, 1.0, (1.55016, 63.07)),  # 20
        (49.7171, d21, None),
        (-64.4158, 1.2, (1.5168, 63.88)),
        (-54.8198, d23, None),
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
