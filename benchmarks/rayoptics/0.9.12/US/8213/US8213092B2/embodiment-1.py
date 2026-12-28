"""US8213092B2/embodiment-1: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.27 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.27, 35.48, 30.44, 1.47, 2.16, 3.98),
    2: (18.39, 4.12, 11.9, 4.04, 8.19, 6.59, 9.46),
    3: (34.8, 7.0, 6.35, 1.72, 15.29, 20.6, 4.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (254.808, 3.16526e-05, -2.85365e-07, 1.3946e-09, 6.7612e-12),
    2: (-1.44612, 3.27979e-04, -4.91455e-07, 4.70003e-09, 5.68713e-11),
    6: (0.268863, -7.05822e-05, 7.96025e-09, 6.29756e-08, 1.7798e-09),
    7: (-62.8353, 4.94545e-05, 1.22402e-06, 1.49709e-07, 1.19362e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-196.035, 1.3, (1.84862, 40)),  # 1
        (7.333, 2.61, None),
        (12.234, 2.0, (1.94595, 18)),
        (22.2, d4, None),
        (0.0, -0.6, None),  # 5: stop
        (9.518, 2.6, (1.76414, 49)),
        (214.141, 0.39, None),
        (8.427, 2.35, (1.804, 46.6)),
        (-22.459, 0.6, (2.0033, 28.3)),
        (5.869, 2.09, None),  # 10
        (23.556, 1.7, (1.744, 44.8)),
        (-27.683, 0.0, None),
        (0.0, d13, None),
        (-20.085, 0.65, (1.70154, 41.2)),
        (-44.834, 0.0, None),  # 15
        (0.0, d16, None),
        (22.89, 1.65, (1.60311, 60.6)),
        (-52.715, d18, None),
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.64, None),  # 20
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
