"""US8023814B2/example-3: zoom lens, 18 elements, 13.882 to 135.292 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (13.8816, 4.00307, 21.54645, 0.6598, 2.0929, 18.912, 1.9384, 10.690648),
    2: (44.31, 5.40538, None, 22.7406, 3.2189, 8.7968, 19.7994, 10.713505),
    3: (135.2916, 5.99705, None, 41.721, 7.1676, 2.7269, 32.3388, 10.741326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-4.63021, 2.48887e-05, -8.40845e-08, -7.99164e-10, 8.24811e-12, -1.11332e-14),
    13: (0.0, -4.90964e-05, 1.59884e-06, -3.80642e-08, 1.89425e-11, 6.27292e-12),
    14: (-48.0635, -4.73983e-05, 1.93516e-06, -5.59716e-08, 5.06744e-10, 7.60511e-13),
    16: (0.0, -8.98901e-06, 1.86825e-07, -2.18893e-09, -6.51294e-11, -7.88436e-14),
    17: (0.0, 2.49414e-05, -5.17973e-08, 1.07578e-09, -1.09559e-10, 2.6243e-13),
    22: (0.0, 3.00044e-05, 9.15117e-08, 7.25391e-09, -7.93499e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.5736, 1.5004, (1.84666, 23.8)),  # 1
        (49.1665, 5.9551, (1.497, 81.6)),
        (-2809.3753, 0.15, None),
        (47.7446, 4.9876, (1.713, 53.9)),
        (153.0947, d5, None),  # 5
        (73.9972, 0.1, (1.51358, 51.6)),
        (52.3245, 1.1, (1.883, 40.8)),
        (11.8798, 6.0865, None),
        (-19.9486, 0.8035, (1.883, 40.8)),
        (-51.9534, 0.8448, None),  # 10
        (29.6233, 2.5921, (1.94595, 18)),
        (-56.591, d12, None),
        (-19.8656, 1.2066, (1.8042, 46.5)),
        (121.1078, d14, None),
        (0.0, 0.8188, None),  # 15: stop
        (23.3178, 2.3602, (1.694, 56.3)),
        (-61.4197, 1.014, None),
        (14.7105, 3.2794, (1.713, 53.9)),
        (-214.8863, 0.843, (2.00069, 25.5)),
        (15.1561, 1.6184, None),  # 20
        (29.4778, 4.925, (1.59201, 67)),
        (-21.2943, 0.9414, None),
        (84.7816, 3.0008, (1.80519, 25.4)),
        (-13.9968, 0.8339, (1.83481, 42.7)),
        (16.546, 1.6599, None),  # 25
        (22.5939, 4.2083, (1.497, 81.6)),
        (-15.3261, 0.8, (1.83481, 42.7)),
        (-61.4534, 1.4938, None),
        (-15.3984, 0.8, (1.726, 53.4)),
        (-31.4097, 0.1, None),  # 30
        (36.457, 2.5042, (1.51633, 64)),
        (-64.853, d32, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d34, None),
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
