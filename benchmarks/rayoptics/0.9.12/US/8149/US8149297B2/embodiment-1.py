"""US8149297B2/embodiment-1: zoom lens, 12 elements, 4.301 to 47.438 mm, f/3.28 to 5.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3007, 3.27846, 42.8104, 0.305, 15.218, 4.1289, 3.7055, 0.875403),
    2: (13.8388, 4.28177, None, 8.7502, 4.9127, 3.9787, 8.5621, 0.869128),
    3: (47.4383, 5.08881, None, 18.1095, 1.24, 12.8898, 2.8635, 0.865877),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.228822, -1.79052e-03, -2.03953e-04, 6.65739e-05, -2.75026e-05, 5.38981e-06, -5.53822e-07, 2.31265e-08),
    20: (0.0, -7.84816e-04, 6.11566e-05, -8.70671e-06, 2.07853e-07, 1.30642e-08, -4.9535e-10, 9.73908e-14),
    21: (0.0, -9.08686e-04, 7.9905e-05, -1.33973e-05, 7.26054e-07, -1.80771e-08, 3.95939e-10, -6.83275e-12),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.995, 0.75, (1.84666, 23.8)),  # 1
        (19.061, 0.01, (1.56732, 42.8)),
        (19.061, 2.847, (1.497, 81.6)),
        (106.498, 0.15, None),
        (19.937, 2.179, (1.72916, 54.7)),  # 5
        (66.383, d6, None),
        (46.758, 0.4, (1.883, 40.8)),
        (5.204, 2.92, None),
        (-27.856, 0.4, (1.7859, 43.9)),
        (12.367, 0.475, None),  # 10
        (10.232, 1.341, (1.94595, 18)),
        (48.882, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.297, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.402, 1.399, (1.80359, 40.8)),
        (50.506, 0.01, (1.56732, 42.8)),
        (50.506, 0.4, (1.84666, 23.8)),
        (5.31, d19, None),
        (11.714, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
