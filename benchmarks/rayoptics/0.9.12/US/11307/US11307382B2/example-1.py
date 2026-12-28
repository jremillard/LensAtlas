"""US11307382B2/example-1: camera lens, 12 elements, 82.79 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.79 / 1.86
HALF_FIELD = 14.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.67, 3.89, (1.60311, 60.6)),  # 1
    (-13453.197, 0.15, None),
    (40.964, 6.24, (1.497, 81.5)),
    (152.598, 9.64, None),
    (35.061, 4.1, (1.59282, 68.6)),  # 5
    (77.304, 1.29, None),
    (306.296, 1.2, (1.72825, 28.5)),
    (29.098, 10.1, None),
    (0.0, 2.42, None),  # 9: stop
    (81.557, 2.46, (1.90043, 37.4)),  # 10
    (-367.944, 1.47, None),
    (-3014.564, 1.2, (1.64769, 33.8)),
    (57.651, 2.98, None),
    (-197.606, 2.79, (1.92286, 20.9)),
    (-37.449, 1.0, (1.72047, 34.7)),  # 15
    (46.613, 3.18, None),
    (54.242, 5.78, (1.67003, 47.2)),
    (-68.72, 1.54, None),
    (-38.31, 1.4, (1.56732, 42.8)),
    (82.874, 0.82, None),  # 20
    (48.826, 9.38, (1.7725, 49.6)),
    (-51.165, 10.69, None),
    (-31.058, 1.6, (1.84666, 23.8)),
    (-64.222, 15.894259, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
