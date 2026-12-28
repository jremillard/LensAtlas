"""US9645367B2/table-10: zoom lens, 18 elements, 153.7 to 485.4 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d8, d16, d25, d32
    1: (153.7, 4.6, 7.9, 36.234, 43.068, 31.94, 23.059, 49.434084),
    2: (274.98, 5.1, 4.4, 104.733, 21.232, 25.687, 15.269, 63.482452),
    3: (485.4, 5.7, 2.5, 156.731, 3.5, 13.033, 1.9, 89.505197),
}


def rows(d5, d8, d16, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (276.89, 3.0, (1.8061, 40.9)),  # 1
        (127.962, 9.494, (1.497, 81.6)),
        (1476.19, 0.1, None),
        (172.079, 9.121, (1.497, 81.6)),
        (-922.48, d5, None),  # 5
        (130.719, 5.509, (1.71736, 29.5)),
        (-271.448, 3.169, (1.7432, 49.3)),
        (58.102, d8, None),
        (84.414, 3.935, (1.497, 81.6)),
        (-427.703, 1.694, None),  # 10
        (-76.955, 1.45, (1.8061, 40.9)),
        (427.083, 1.75, None),
        (55.509, 6.172, (1.62004, 36.3)),
        (-95.12, 1.45, (1.72916, 54.7)),
        (121.155, 4.7, None),  # 15
        (0.0, d16, None),  # 16: stop
        (677.151, 1.55, (1.71736, 29.5)),
        (80.575, 0.7, None),
        (117.012, 6.286, (1.58313, 59.4)),
        (-82.863, 0.3, None),  # 20
        (119.646, 8.136, (1.58913, 61.2)),
        (-40.943, 1.4, (1.7495, 35.3)),
        (-706.21, 0.1, None),
        (70.564, 4.98, (1.65844, 50.9)),
        (-247.208, d25, None),  # 25
        (140.606, 1.3, (1.83481, 42.7)),
        (42.727, 3.457, None),
        (-2015.067, 4.946, (1.71736, 29.5)),
        (-39.267, 1.3, (1.497, 81.6)),
        (2519.443, 20.053, None),  # 30
        (-48.532, 1.2, (1.804, 46.6)),
        (-153.423, d32, None),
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
