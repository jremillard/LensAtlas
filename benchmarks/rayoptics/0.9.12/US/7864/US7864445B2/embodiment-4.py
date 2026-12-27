"""US7864445B2/embodiment-4: zoom lens, 23 elements, 72.13 to 193.98 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d10, d17, d22, d42
    1: (72.13, 2.9, 17.0, 1.98, 24.9, 14.04, 55.077008),
    2: (135.0, 2.9, None, 27.47, 12.73, 0.73, 55.065777),
    3: (193.98, 2.9, None, 36.56, 1.08, 3.28, 55.083175),
}


def rows(d10, d17, d22, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (178.396, 2.8, (1.7495, 35.3)),  # 1
        (96.817, 1.92, None),
        (141.267, 6.63, (1.497, 81.5)),
        (-796.577, 0.1, None),
        (70.062, 6.78, (1.497, 81.5)),  # 5
        (160.912, 15.0, None),
        (60.738, 2.2, (1.7552, 27.5)),
        (52.804, 2.43, None),
        (71.24, 8.45, (1.43387, 95.1)),
        (-708.169, d10, None),  # 10
        (-297.561, 1.4, (1.804, 46.6)),
        (37.661, 5.57, None),
        (-71.442, 1.4, (1.497, 81.5)),
        (41.86, 5.23, (1.84666, 23.9)),
        (852.898, 2.51, None),  # 15
        (-62.738, 1.4, (1.6968, 55.5)),
        (-418.998, d17, None),
        (173.45, 4.69, (1.6779, 55.3)),
        (-72.652, 0.15, None),
        (883.115, 5.85, (1.497, 81.5)),  # 20
        (-42.273, 1.45, (1.834, 37.2)),
        (-132.104, d22, None),
        (0.0, 0.39, None),  # 23: stop
        (62.489, 3.69, (1.804, 46.6)),
        (346.067, 0.2, None),  # 25
        (56.94, 5.26, (1.7725, 49.6)),
        (121.261, 1.67, None),
        (-292.931, 1.6, (1.74, 28.3)),
        (41.019, 8.0, (1.497, 81.5)),
        (-94.863, 3.2, None),  # 30
        (2600.152, 4.01, (1.80518, 25.4)),
        (-56.623, 1.4, (1.58313, 59.4)),
        (37.268, 4.66, None),
        (-70.799, 1.4, (1.744, 44.8)),
        (1687.221, 3.6, None),  # 35
        (199.804, 3.81, (1.804, 46.6)),
        (-85.157, 4.81, None),
        (218.272, 9.53, (1.48749, 70.2)),
        (-30.19, 2.0, (1.834, 37.2)),
        (-117.78, 5.0, None),  # 40
        (99.886, 2.8, (1.834, 37.2)),
        (265.603, d42, None),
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
