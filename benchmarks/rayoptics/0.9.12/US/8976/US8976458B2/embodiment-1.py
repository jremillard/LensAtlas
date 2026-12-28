"""US8976458B2/embodiment-1: telephoto lens, 15 elements, 146.214 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 146.214 / 2.91
HALF_FIELD = 4.1995

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.5645, 4.6924, (1.92286, 20.9)),  # 1
    (135.4931, 0.2, None),
    (62.5162, 5.7968, (1.437, 95.1)),
    (320.4042, 0.2, None),
    (46.679, 7.0475, (1.59349, 67)),  # 5
    (3705.0386, 1.6, (1.90366, 31.3)),
    (62.156, 10.1213, None),
    (37.4456, 1.3, (2.00069, 25.5)),
    (21.729, 6.303, (1.437, 95.1)),
    (97.5998, 2.427, None),  # 10
    (122.0685, 1.05, (1.62041, 60.3)),
    (38.5429, 14.2504, None),
    (0.0, 2.0, None),  # 13: stop
    (60.3918, 3.5923, (1.7725, 49.6)),
    (-27.3494, 1.0, (1.74077, 27.8)),  # 15
    (20.3952, 2.6624, None),
    (34.4719, 2.5155, (1.883, 40.8)),
    (-132.9454, 3.0397, None),
    (-44.9332, 1.2, (1.92286, 20.9)),
    (12.1735, 8.1233, (1.84666, 23.8)),  # 20
    (-15.4531, 0.8, (1.8042, 46.5)),
    (46.8866, 7.9192, None),
    (-254.9642, 2.1187, (1.92286, 20.9)),
    (-35.7963, 5.6736, None),
    (-21.0709, 1.5992, (1.48749, 70.4)),  # 25
    (-17.3788, 35.3477, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
