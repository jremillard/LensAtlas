"""US8339713B2/example-7: zoom lens, 16 elements, 55.89 to 294 mm, f/4.12 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d27
    1: (55.89, 4.12, 14.83, 2.8, 40.62, 43.880136),
    2: (130.58, 4.52, None, 42.17, 24.7, 48.940318),
    3: (294.0, 5.88, None, 54.61, 2.41, 72.71221),
}


def rows(d5, d10, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (309.2863, 5.0, (1.5168, 64.19)),  # 1
        (-230.6427, 0.2, None),
        (73.7181, 2.0, (1.80518, 25.42)),
        (51.9573, 8.1, (1.497, 81.54)),
        (725.4831, d5, None),  # 5
        (-226.8215, 1.2, (1.741, 52.64)),
        (19.8012, 3.94, (1.84666, 23.78)),
        (43.4322, 3.67, None),
        (-39.2946, 1.2, (1.804, 46.57)),
        (-174.1508, d10, None),  # 10
        (0.0, 1.8, None),  # 11: stop
        (56.7621, 3.88, (1.804, 46.57)),
        (-92.1472, 0.9, None),
        (37.7808, 7.33, (1.497, 81.54)),
        (-37.9814, 1.41, (1.90366, 31.27)),  # 15
        (37.9965, 0.2, None),
        (25.0724, 4.7, (1.60311, 60.64)),
        (-155.2762, 11.85, None),
        (354.8716, 1.0, (1.7725, 49.6)),
        (19.4822, 2.13, (2.00069, 25.46)),  # 20
        (28.8252, 3.0, None),
        (67.6926, 4.5, (1.62004, 36.26)),
        (-20.5128, 2.5, (1.741, 52.64)),
        (-37.6961, 2.07, None),
        (-22.337, 4.33, (1.58913, 61.13)),  # 25
        (-11.7712, 1.0, (1.72, 50.23)),
        (-39.6485, d27, None),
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
