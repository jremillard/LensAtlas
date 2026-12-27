"""US8587877B2/table-3: camera lens, 8 elements, 7.839 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 7.839 / 3.6
HALF_FIELD = 44.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.323, 2.0, (1.8042, 46.5)),  # 1
    (13.889, 6.831, None),
    (72.755, 2.0, (1.713, 53.9)),
    (8.108, 8.015, None),
    (19.814, 6.3, (1.84666, 23.8)),  # 5
    (-500.0, 1.761, None),
    (0.0, 2.097, None),  # 7: stop
    (-26.81, 4.4, (1.713, 53.9)),
    (-14.932, 0.15, None),
    (61.554, 4.3, (1.618, 63.4)),  # 10
    (-7.66, 0.824, (1.84666, 23.8)),
    (-17.322, 2.564, None),
    (-18.819, 0.8, (1.84666, 23.8)),
    (-29.367, 3.958, None),
    (192.518, 3.0, (1.618, 63.4)),  # 15
    (-27.082, 15.073337, None),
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
