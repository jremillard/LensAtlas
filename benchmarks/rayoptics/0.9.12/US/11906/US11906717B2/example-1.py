"""US11906717B2/example-1: zoom lens, 23 elements, 72.8 to 287.997 mm, f/4.55 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d23, d27, d31, d35
    1: (72.8, 4.54605, 16.6501, 3.2665, 35.1758, 9.687, 4.2909, 11.3199, 28.6871, 22.631179),
    2: (144.7974, 5.43172, 8.3925, 33.0367, 19.5944, 5.5015, 7.8833, 19.9125, 15.0691, 43.829317),
    3: (287.997, 5.85441, 4.2458, 62.7665, 4.0, 4.773, 3.9453, 36.7084, 1.0, 61.261432),
}


def rows(d6, d12, d19, d23, d27, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.0293, 1.7, (1.90366, 31.3)),  # 1
        (90.2201, 0.2, None),
        (94.6947, 5.47, (1.497, 81.6)),
        (-1397.9052, 0.15, None),
        (71.4589, 5.86, (1.437, 95.1)),  # 5
        (960.248, d6, None),
        (-150.7398, 1.1, (1.58913, 61.3)),
        (61.4845, 1.5325, None),
        (4030.4763, 1.0, (1.59349, 67)),
        (30.7258, 0.01, (1.56732, 42.8)),  # 10
        (30.7258, 2.94, (1.84666, 23.8)),
        (59.5523, d12, None),
        (219.4495, 2.62, (1.87071, 40.7)),
        (-69.3302, 0.2, None),
        (36.1872, 5.29, (1.497, 81.6)),  # 15
        (-38.6611, 0.01, (1.56732, 42.8)),
        (-38.6611, 1.0, (2.001, 29.1)),
        (262.0546, 3.0, None),
        (0.0, d19, None),  # 19: stop
        (-127.3572, 0.8, (1.84666, 23.8)),  # 20
        (226.5087, 0.01, (1.56732, 42.8)),
        (226.5087, 2.79, (1.8061, 33.3)),
        (-44.7184, d23, None),
        (342.1455, 2.45, (1.86966, 20)),
        (-38.6393, 0.01, (1.56732, 42.8)),  # 25
        (-38.6393, 0.6, (1.8061, 33.3)),
        (32.1349, d27, None),
        (67.746, 5.64, (1.65844, 50.9)),
        (-34.5895, 0.01, (1.56732, 42.8)),
        (-34.5895, 1.2, (1.92286, 20.9)),  # 30
        (-51.3411, d31, None),
        (-69.6444, 3.87, (1.85883, 30)),
        (-28.1286, 0.01, (1.56732, 42.8)),
        (-28.1286, 1.3, (1.8042, 46.5)),
        (110.5423, d35, None),  # 35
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
