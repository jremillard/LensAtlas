"""US8125561B2/example-1: zoom lens, 10 elements, 4.425 to 20.293 mm, f/3.73 to 5.55. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d11, d14, d19, d21
    1: (4.42534, 3.7337, 36.51, 0.2, 5.3825, 3.34694, 1.1807, 0.95408),
    2: (9.47561, 4.9553, None, 2.67951, 2.90335, 1.5992, 1.26308, 2.61745),
    3: (20.29298, 5.5498, None, 5.48323, 0.1, 0.8, 0.72923, 3.95408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-2.6653, 9.8957e-04, -4.6394e-06, 0.0),
    6: (-1.4021, 3.908e-04, -7.6021e-06, 0.0),
    7: (-0.243, 5.6987e-04, -6.0011e-06, 0.0),
    8: (6.0552, 7.4503e-04, -8.9224e-05, 3.023e-05),
    9: (-3.439, 1.0196e-02, -7.2796e-04, -1.026e-04),
    10: (-2.8336, -1.7718e-03, 2.0966e-03, -3.2212e-04),
    11: (10.0, -3.6624e-03, 7.5573e-04, -3.5997e-05),
    12: (-0.0803, -4.3727e-04, 6.1016e-06, 0.0),
    15: (-0.7845, 1.5174e-03, 8.7073e-05, -9.7159e-06),
    16: (-4.05, 5.2919e-04, -1.2661e-04, -8.2475e-06),
    19: (10.0, 5.0326e-03, 2.7641e-04, 1.8485e-04),
    23: (-4.2859, -3.3025e-03, 6.7681e-05, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (85.3974, 0.6, (1.82918, 24.06)),
        (9.5867, 1.2221, None),
        (0.0, 6.0, (1.91048, 31.32)),
        (0.0, 0.2, None),  # 5
        (8.6257, 1.7832, (1.59412, 67.02)),
        (-8.7914, d7, None),
        (-8.5116, 0.6, (1.74678, 49.34)),
        (2.6048, 0.2922, None),
        (3.4706, 0.9153, (1.63895, 23.27)),  # 10
        (15.6941, d11, None),
        (9.9874, 0.6212, (1.53296, 55.69)),
        (0.0, 0.2, None),
        (0.0, d14, None),  # 14: stop
        (3.5841, 2.1753, (1.53296, 55.69)),  # 15
        (-12.6232, 0.2989, None),
        (14.8979, 1.3733, (1.49846, 81.54)),
        (-3.5926, 1.8322, (1.82918, 24.06)),
        (-27.229, d19, None),
        (-4.5358, 0.5, (1.83945, 42.71)),  # 20
        (7.1978, d21, None),
        (131.7049, 2.0199, (1.53296, 55.69)),
        (-3.2968, 0.0, None),
        (0.0, 0.2, None),
        (0.0, 0.3, (1.51825, 64.14)),  # 25
        (0.0, 0.8, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
