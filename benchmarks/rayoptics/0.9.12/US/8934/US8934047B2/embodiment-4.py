"""US8934047B2/embodiment-4: zoom lens, 23 elements, 7.9 to 165.9 mm, f/1.9 to 2.7. RayOptics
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
STOP = 24  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (7.9, 1.9, 34.85, 0.75, 54.82, 5.91),
    2: (165.9, 2.7, 1.9, 53.93, 5.47, 2.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (18.2549, 1.79379e-06, -2.6149e-08, 6.53743e-11, -1.98244e-13),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-291.857, 2.3, (1.801, 35)),  # 1
        (172.252, 4.82, None),
        (691.619, 2.3, (1.72825, 28.5)),
        (101.378, 15.09, (1.43875, 94.9)),
        (-199.83, 0.4, None),  # 5
        (155.329, 9.88, (1.456, 90.3)),
        (-284.296, 0.54, None),
        (156.793, 9.53, (1.72916, 54.7)),
        (-264.653, 0.15, None),
        (62.293, 6.12, (1.7725, 49.6)),  # 10
        (117.871, d11, None),
        (83.778, 1.1, (1.83481, 42.7)),
        (14.569, 10.71, None),
        (-28.676, 3.9, (1.92286, 18.9)),
        (-21.883, 0.8, (1.83481, 42.7)),  # 15
        (-75.104, 0.71, None),
        (29.869, 6.65, (1.69895, 30.1)),
        (-59.791, 7.6, None),
        (-53.14, 0.8, (1.883, 40.8)),
        (49.203, d20, None),  # 20
        (-28.427, 0.75, (1.7432, 49.3)),
        (45.502, 2.41, (1.84666, 23.8)),
        (-1121.394, d23, None),
        (0.0, 1.3, None),  # 24: stop
        (193.302, 5.02, (1.67003, 47.2)),  # 25
        (-48.648, 0.15, None),
        (-1546.554, 2.0, (1.56732, 42.8)),
        (-193.197, 0.15, None),
        (52.351, 7.18, (1.48749, 70.2)),
        (-35.189, 1.0, (1.883, 40.8)),  # 30
        (-127.497, 36.6, None),
        (44.582, 6.25, (1.48749, 70.2)),
        (-57.976, 0.91, None),
        (-203.971, 1.0, (1.883, 40.8)),
        (25.675, 7.21, (1.48749, 70.2)),  # 35
        (-158.827, 0.15, None),
        (32.65, 8.82, (1.48749, 70.2)),
        (-39.316, 1.0, (1.883, 40.8)),
        (-274.04, 0.34, None),
        (47.813, 3.24, (1.57501, 41.5)),  # 40
        (161.118, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.5, None),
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
