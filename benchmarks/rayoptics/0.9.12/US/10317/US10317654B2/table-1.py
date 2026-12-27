"""US10317654B2/table-1: zoom lens, 15 elements, 56.6 to 194 mm, f/4.11 to 5.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d26
    1: (56.6, 4.11, 14.23, 2.595, 28.666, 5.674, 23.644889),
    2: (135.0, 5.27, None, 24.025, 9.576, 12.431, 39.592992),
    3: (194.0, 5.82, None, 28.556, 1.98, 12.086, 52.681879),
}


def rows(d5, d10, d12, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.1394, 5.8, (1.48749, 70.31)),  # 1
        (1133.2099, 0.1, None),
        (82.002, 1.5, (1.6727, 32.19)),
        (33.978, 6.2, (1.5168, 63.88)),
        (133.9229, d5, None),  # 5
        (-577.3429, 1.0, (1.7725, 49.62)),
        (21.5312, 3.4, (1.84666, 23.8)),
        (63.3609, 3.4167, None),
        (-39.1089, 1.0, (1.62299, 58.12)),
        (126.2187, d10, None),  # 10
        (2276.1596, 3.2242, (1.603, 65.44)),
        (-37.4736, d12, None),
        (23.647, 3.8, (1.48749, 70.31)),
        (161.4472, 0.1, None),
        (35.8671, 4.4658, (1.49782, 82.57)),  # 15
        (-50.2203, 1.6, (1.902, 25.26)),
        (64.6451, 5.3469, None),
        (0.0, 7.4591, None),  # 18: stop
        (-157.1854, 2.9, (1.85026, 32.35)),
        (-14.7113, 0.9, (1.795, 45.31)),  # 20
        (35.0299, 2.2, None),
        (29.4465, 1.0, (1.8061, 40.97)),
        (21.3319, 3.3, (1.60342, 38.03)),
        (-48.3688, 11.6956, None),
        (-16.7768, 1.0, (1.744, 44.81)),  # 25
        (-31.2907, d26, None),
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
