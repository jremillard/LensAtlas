"""US8908298B2/embodiment-1: zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d25, d29
    1: (15.3, 2.8, 17.3, 9.94, 5.53, 4.656, 12.279, 0.526116),
    2: (26.0, 3.3, 10.1, 20.139, 2.925, 2.016, 16.113, 0.523793),
    3: (44.1, 3.6, 5.9, 31.784, 1.25, 0.6, 17.53, 0.523741),
}


def rows(d5, d12, d16, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.433, 1.0, (1.834, 37.3)),  # 1
        (45.146, 4.465, (1.497, 81.6)),
        (-80.907, 1.565, None),
        (31.901, 3.48, (1.497, 81.6)),
        (100.848, d5, None),  # 5
        (-103.008, 0.9, (1.72916, 54.7)),
        (15.933, 0.943, None),
        (254.817, 1.0, (1.64853, 57.9)),
        (9.661, 2.282, (1.847, 23.8)),
        (55.564, 3.346, None),  # 10
        (-15.536, 0.9, (1.7, 55.7)),
        (106.94, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (29.456, 2.457, (1.48749, 70.3)),
        (-8.401, 0.9, (1.805, 36.7)),  # 15
        (-17.296, d16, None),
        (13.62, 2.714, (1.7674, 50.1)),
        (-144.276, 0.1, None),
        (12.585, 2.436, (1.497, 81.6)),
        (-40.079, 1.4, (1.77543, 37)),  # 20
        (8.987, 1.286, None),
        (31.383, 3.58, (1.83251, 42.7)),
        (-20.595, 1.455, None),
        (-8.341, 3.029, (1.847, 23.8)),
        (-12.048, d25, None),  # 25
        (0.0, 0.55, (1.51633, 64.1)),
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d29, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
