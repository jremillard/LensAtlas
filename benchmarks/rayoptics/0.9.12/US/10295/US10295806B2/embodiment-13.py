"""US10295806B2/embodiment-13: zoom lens, 23 elements, 10 to 25 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d16, d23, d26, d30
    1: (10.0, 4.0, 57.26, 1.0, 26.97, 10.7, 1.3),
    2: (15.33, 4.0, 45.41, 13.5, 14.47, 6.04, 5.96),
    3: (25.0, 4.0, 31.88, 26.01, 1.96, 0.96, 11.04),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.20252, 6.93162e-06, -3.48364e-09, 1.15224e-12),
    4: (-0.892189, 9.47333e-06, 1.43616e-08, -6.89888e-11),
    41: (0.265127, 2.18668e-06, -9.56049e-10, 4.40037e-12),
}  # fmt: skip


def rows(d16, d23, d26, d30):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.875, 2.35, (1.7725, 49.6)),  # 1
        (22.905, 16.18, None),
        (64.613, 1.9, (1.58313, 59.4)),
        (19.323, 9.47, None),
        (147.352, 1.9, (1.6968, 55.5)),  # 5
        (37.841, 5.03, None),
        (51.441, 1.9, (1.59522, 67.7)),
        (28.629, 8.53, (1.6727, 32.1)),
        (-250.401, 1.18, None),
        (80.712, 5.39, (1.62041, 60.3)),  # 10
        (-199.467, 4.62, None),
        (605.988, 1.5, (1.85478, 24.8)),
        (26.482, 5.16, (1.497, 81.5)),
        (142.077, 0.2, None),
        (51.952, 7.04, (1.76385, 48.5)),  # 15
        (-51.034, d16, None),
        (410.168, 1.0, (1.883, 40.8)),
        (19.46, 3.25, None),
        (-103.953, 1.0, (1.7725, 49.6)),
        (86.083, 1.0, None),  # 20
        (37.125, 1.0, (1.497, 81.5)),
        (31.52, 2.48, (1.85478, 24.8)),
        (445.525, d23, None),
        (0.0, 1.41, None),  # 24: stop
        (86.927, 2.5, (1.6968, 55.5)),  # 25
        (-754.927, d26, None),
        (27.82, 1.15, (1.95375, 32.3)),
        (17.29, 0.16, None),
        (17.185, 5.31, (1.48749, 70.2)),
        (-35.18, d30, None),  # 30
        (-39.396, 1.15, (1.883, 40.8)),
        (31.057, 5.12, (1.84666, 23.8)),
        (-58.946, 14.36, None),
        (51.155, 4.96, (1.48749, 70.2)),
        (-47.333, 0.2, None),  # 35
        (-149.89, 1.3, (1.95375, 32.3)),
        (19.099, 6.12, (1.497, 81.5)),
        (-276.992, 6.54, None),
        (130.257, 10.23, (1.497, 81.5)),
        (-20.271, 2.0, (2.001, 29.1)),  # 40
        (-25.872, 40.83, None),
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
