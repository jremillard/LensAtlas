"""US9684155B2/example-1: zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d13, d14, d20, d30
    1: (11.33, 4.12, 62.36, 26.47, 9.51, 1.74, 3.29, 39.88),
    2: (17.32, 4.12, 51.32, 7.95, 6.65, 1.51, 3.52, 52.64),
    3: (23.28, 4.12, 42.9, 0.51, 3.8, 1.29, 3.74, 65.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.07039e-06, -3.66524e-09, 2.14684e-12, -1.59746e-16, -3.49877e-19, 1.41029e-22),
    4: (-3.08703, 3.79875e-05, -6.27286e-08, 1.2997e-11, 1.49707e-14, 0.0, 0.0),
    6: (0.0, 1.15171e-05, -2.29358e-09, 2.08815e-10, -7.57344e-13, 1.20672e-15, 0.0),
    30: (0.0, 1.96961e-05, 3.33943e-08, 2.90343e-11, -2.002e-13, 7.23046e-15, 0.0),
}  # fmt: skip


def rows(d12, d13, d14, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.402, 3.1, (1.7725, 49.6)),  # 1
        (32.787, 10.7, None),
        (42.207, 3.2, (1.58443, 59.4)),
        (20.133, 10.96, None),
        (100.037, 2.6, (1.85, 40.3)),  # 5
        (47.753, 5.77, None),
        (313.541, 1.3, (1.59522, 67.7)),
        (24.146, 7.54, None),
        (-76.811, 1.15, (1.43875, 94.9)),
        (64.103, 0.89, None),  # 10
        (39.327, 6.4, (1.72047, 34.7)),
        (-123.615, d12, None),
        (0.0, d13, None),
        (0.0, d14, None),  # 14: stop
        (20.914, 1.1, (2.001, 29.1)),  # 15
        (15.6, 7.47, (1.57501, 41.5)),
        (-34.531, 2.04, None),
        (-26.292, 0.9, (1.91082, 35.3)),
        (68.346, 2.28, (1.80518, 25.4)),
        (-87.663, d20, None),  # 20
        (0.0, 0.0, None),
        (29.727, 0.95, (1.883, 40.8)),
        (14.164, 6.33, (1.51742, 52.4)),
        (-97.092, 0.95, (1.83481, 42.7)),
        (117.819, 0.15, None),  # 25
        (22.677, 6.42, (1.497, 81.5)),
        (-27.253, 0.2, None),
        (-210.616, 1.1, (1.883, 40.8)),
        (16.507, 7.0, (1.58313, 59.4)),
        (-89.025, d30, None),  # 30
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
