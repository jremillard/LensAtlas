"""US11409086B2/example-6: zoom lens, 17 elements, 51.27 to 244.63 mm, f/4.64 to 6.43. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d27, d31
    1: (51.27, 4.64, 16.2, 11.4, 36.081, 4.763, 28.854, 17.347),
    2: (86.15, 5.28, None, 34.72, 22.431, 7.799, 24.848, 23.137),
    3: (244.63, 6.43, None, 70.201, 3.0, 3.0, 26.29, 40.477),
}


def rows(d5, d12, d24, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.47132, 4.09, (1.5168, 64.1)),  # 1
        (-1133.5775, 0.1, None),
        (117.3809, 2.3, (1.60342, 38)),
        (41.0576, 6.3, (1.48749, 70.3)),
        (450.0, d5, None),  # 5
        (268.8, 1.2, (1.79952, 42.1)),
        (48.94615, 2.3, None),
        (-47.17533, 1.2, (1.795, 45.3)),
        (47.57821, 2.22, (1.94595, 18)),
        (-261.40114, 0.65, None),  # 10
        (-88.50282, 1.0, (1.95375, 32.3)),
        (-457.30902, d12, None),
        (74.4532, 4.69, (1.497, 81.6)),
        (-26.85628, 1.25, (1.90366, 31.3)),
        (-70.82707, 0.1, None),  # 15
        (34.87737, 2.53, (1.56883, 56)),
        (753.45804, 2.0, None),
        (0.0, 14.926, None),  # 18: stop
        (63.90081, 1.65, (1.902, 25.3)),
        (26.1526, 0.955, None),  # 20
        (85.0, 2.21, (1.744, 44.8)),
        (-85.0001, 0.1, None),
        (24.32112, 2.36, (1.744, 44.8)),
        (64.74483, d24, None),
        (40.01001, 2.49, (1.80518, 25.4)),  # 25
        (-52.73825, 1.25, (1.8044, 39.6)),
        (21.52211, d27, None),
        (-39.08091, 3.32, (1.56384, 60.7)),
        (-20.68916, 0.32, None),
        (-24.78916, 1.25, (1.91082, 35.2)),  # 30
        (-53.86318, d31, None),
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
