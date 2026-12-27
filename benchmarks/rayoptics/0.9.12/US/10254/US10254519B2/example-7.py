"""US10254519B2/example-7: zoom lens, 19 elements, 115.1 to 172.35 mm, f/3.89 to 5.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d25, d29, d32, d34
    1: (115.1, 3.89, 10.76, 36.928, 2.861, 22.554, 38.792693),
    2: (172.35, 5.82, None, 2.0, 12.52, 3.086, 83.523249),
}


def rows(d25, d29, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.0, (1.84666, 23.78)),  # 1
        (65.7156, 2.408, None),
        (133.1096, 6.347, (1.603, 65.44)),
        (-123.5925, 0.2, None),
        (132.9251, 4.23, (1.618, 63.34)),  # 5
        (-4863.7382, 0.2, None),
        (49.2419, 8.193, (1.59319, 67.9)),
        (-1419.3583, 1.358, None),
        (-360.7282, 1.0, (1.804, 46.6)),
        (67.2891, 0.984, None),  # 10
        (98.3174, 5.536, (1.84666, 23.78)),
        (-80.3928, 1.0, (1.67003, 47.14)),
        (57.3075, 30.568, None),
        (-1099.7948, 2.91, (1.7432, 49.26)),
        (-117.83, 0.491, None),  # 15
        (-335.2753, 1.0, (1.7495, 35.25)),
        (29.7653, 8.235, (1.734, 51.51)),
        (-59.6194, 1.0, None),
        (-410.0361, 1.0, (1.804, 46.6)),
        (25.6785, 4.226, (1.80518, 25.45)),  # 20
        (67.4218, 3.042, None),
        (0.0, 3.998, None),  # 22: stop
        (-34.6979, 1.0, (1.54072, 46.97)),
        (-106.2485, 2.595, (1.834, 37.18)),
        (-62.3688, d25, None),  # 25
        (102.3629, 5.273, (1.603, 65.44)),
        (-190.8223, 0.765, None),
        (97.0702, 4.965, (1.5168, 63.88)),
        (-516.8391, d29, None),
        (90.012, 6.672, (1.603, 65.44)),  # 30
        (-89.3631, 1.0, (1.84666, 23.78)),
        (476.1681, d32, None),
        (960.7503, 1.0, (1.744, 44.81)),
        (45.9732, d34, None),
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
