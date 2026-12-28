"""US11175485B2/example-8: zoom lens, 17 elements, 72.1 to 292 mm, f/4.6 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d30
    1: (72.1, 4.6, 16.78, 2.0, 40.783, 2.0, 38.517967),
    2: (99.9, 4.77, 11.91, 25.713, 32.701, 3.163, 40.077985),
    3: (292.0, 5.88, 4.13, 69.58, 2.0, 5.584, 57.932145),
}


def rows(d5, d13, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (384.8872, 4.307, (1.48749, 70.31)),  # 1
        (-459.3665, 0.2, None),
        (108.5471, 1.7, (1.62004, 36.4)),
        (59.1633, 8.722, (1.497, 81.73)),
        (-3828.8091, d5, None),  # 5
        (116.0785, 1.0, (1.7725, 49.62)),
        (33.3782, 6.789, None),
        (34.8547, 5.123, (1.64769, 33.73)),
        (-166.2311, 1.0, (1.804, 46.6)),
        (68.6485, 5.021, None),  # 10
        (-58.3172, 1.0, (1.66755, 41.87)),
        (33.1524, 3.543, (1.80518, 25.45)),
        (108.5224, d13, None),
        (80.6236, 4.111, (1.7725, 49.62)),
        (-73.7947, 0.2, None),  # 15
        (32.8485, 5.846, (1.497, 81.73)),
        (-53.439, 1.2, (1.85026, 32.35)),
        (100.1735, 1.748, None),
        (0.0, 17.032, None),  # 19: stop
        (45.6071, 1.2, (1.801, 34.92)),  # 20
        (18.9488, 5.048, (1.54814, 45.79)),
        (-90.5382, d22, None),
        (-106.0821, 2.387, (1.72825, 28.38)),
        (-35.2284, 2.066, None),
        (-36.889, 1.0, (1.7725, 49.62)),  # 25
        (46.9619, 23.661, None),
        (-21.5153, 1.3, (1.60311, 60.69)),
        (-31.7338, 0.2, None),
        (126.4587, 3.612, (1.7725, 49.62)),
        (-132.9868, d30, None),  # 30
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
