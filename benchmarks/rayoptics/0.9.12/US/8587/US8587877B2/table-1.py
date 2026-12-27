"""US8587877B2/table-1: camera lens, 10 elements, 7.735 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 7.735 / 3.61
HALF_FIELD = 44.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.341, 1.7, (1.8061, 40.7)),  # 1
    (14.839, 6.839, None),
    (76.145, 1.5, (1.713, 53.9)),
    (9.969, 7.965, None),
    (-25.963, 2.15, (1.80518, 25.5)),  # 5
    (-15.329, 0.509, None),
    (-13.756, 0.8, (1.618, 63.4)),
    (-45.14, 0.15, None),
    (19.039, 3.2, (1.80518, 25.5)),
    (102.845, 6.93, None),  # 10
    (0.0, 1.8, None),  # 11: stop
    (-750.0, 1.78, (1.8061, 40.7)),
    (-19.93, 0.17, None),
    (-33.275, 2.9, (1.62041, 60.3)),
    (-7.039, 1.3, (1.84666, 23.8)),  # 15
    (-22.096, 4.566, None),
    (-118.519, 2.8, (1.618, 63.4)),
    (-19.73, 1.75, None),
    (97.641, 3.1, (1.497, 81.6)),
    (-97.641, 16.964657, None),  # 20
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
