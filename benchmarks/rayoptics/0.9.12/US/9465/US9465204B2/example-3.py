"""US9465204B2/example-3: zoom lens, 8 elements, 14.233 to 41.282 mm, f/3.64 to 5.74. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.233, 3.64, 41.2, 17.971, 1.857, 7.634),
    2: (24.25, 4.518, None, 7.749, 5.158, 12.765),
    3: (41.282, 5.738, None, 0.7, 11.607, 15.367),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.6345e-05, -5.0207e-07, 2.1595e-09),
    4: (0.0, -2.26e-05, 0.0, 0.0),
    5: (0.0, -8.7714e-05, 0.0, 0.0),
    6: (0.0, 4.829e-06, -4.7938e-07, 2.6845e-09),
    7: (0.0, -3.2e-05, -3.6289e-07, -3e-09),
    8: (0.0, 7.2057e-05, -4.5933e-07, 0.0),
    14: (0.0, 2.8473e-05, 2.1654e-06, 0.0),
    15: (0.0, 5.6057e-05, 4.7498e-07, -1.1679e-08),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.756, 0.5, (1.804, 46.57)),  # 1
        (9.825, 3.87, None),
        (-59.361, 0.6, (1.53071, 55.69)),
        (20.071, 0.344, None),
        (12.459, 2.108, (1.63493, 23.9)),  # 5
        (33.129, d6, None),
        (11.351, 2.578, (1.8061, 40.88)),
        (-73.783, 1.0, None),
        (0.0, 0.961, None),  # 9: stop
        (54.984, 0.519, (1.8, 29.84)),  # 10
        (6.363, 3.937, (1.497, 81.54)),
        (-18.99, 0.0, None),
        (0.0, d13, None),
        (-38.199, 0.525, (1.53071, 55.69)),
        (13.061, d15, None),  # 15
        (72.188, 3.692, (1.762, 40.1)),
        (-35.038, 14.481, None),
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
