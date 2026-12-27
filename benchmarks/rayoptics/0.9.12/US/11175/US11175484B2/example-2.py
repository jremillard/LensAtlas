"""US11175484B2/example-2: zoom lens, 19 elements, 72.1 to 194 mm, f/4.05 to 4.17. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d12, d28, d32, d34
    1: (72.1, 4.05, 16.91, 2.0, 51.257, 3.0, 20.913, 53.321116),
    2: (99.9, 4.12, None, 19.764, 33.494, 5.617, 18.296, 53.321327),
    3: (194.0, 4.17, None, 51.257, 2.0, 7.657, 16.256, 53.32023),
}


def rows(d5, d12, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.1214, 5.449, (1.48749, 70.31)),  # 1
        (1109.4966, 0.2, None),
        (98.0798, 1.7, (1.8061, 33.34)),
        (61.592, 10.521, (1.497, 81.73)),
        (-7105.2636, d5, None),  # 5
        (380.8979, 1.0, (1.7725, 49.62)),
        (38.2124, 6.936, None),
        (38.1827, 4.034, (1.84666, 23.8)),
        (101.8431, 1.0, (1.804, 46.6)),
        (49.6281, 4.17, None),  # 10
        (-75.5321, 1.0, (1.60311, 60.69)),
        (631.4782, d12, None),
        (43.3989, 5.088, (1.603, 65.44)),
        (-128.0434, 0.2, None),
        (71.7117, 2.953, (1.84666, 23.8)),  # 15
        (1360.1055, 1.671, None),
        (59.5261, 4.661, (1.497, 81.73)),
        (-46.7718, 1.0, (1.902, 25.26)),
        (84.535, 1.82, None),
        (0.0, 6.448, None),  # 20: stop
        (-52.009, 3.604, (1.80518, 25.45)),
        (-20.4107, 1.0, (1.66755, 41.87)),
        (58.3221, 4.156, None),
        (-188.8475, 1.0, (1.90366, 31.27)),
        (27.1167, 5.505, (1.618, 63.34)),  # 25
        (-46.5152, 0.2, None),
        (39.914, 4.5, (1.79952, 42.09)),
        (-111.0815, d28, None),
        (-249.285, 2.7, (1.71736, 29.57)),
        (-47.0764, 0.828, None),  # 30
        (-51.1491, 1.0, (1.6968, 55.52)),
        (31.0004, d32, None),
        (55.1958, 3.487, (1.603, 65.44)),
        (197.9712, d34, None),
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
