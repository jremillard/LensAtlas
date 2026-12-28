"""US8427762B2/example-3: camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2
HALF_FIELD = 12.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (138.034, 3.52, (1.84666, 23.9)),  # 1
    (738.082, 0.15, None),
    (47.229, 6.86, (1.59282, 68.6)),
    (227.689, 0.15, None),
    (35.26, 7.38, (1.59282, 68.6)),  # 5
    (155.898, 0.89, None),
    (196.102, 2.91, (1.76182, 26.5)),
    (26.967, 8.51, None),
    (0.0, 3.18, None),  # 9: stop
    (-127.145, 2.49, (1.84666, 23.9)),  # 10
    (-59.326, 2.0, (1.51742, 52.4)),
    (40.977, 17.86, None),
    (120.512, 2.0, (1.84666, 23.9)),
    (32.454, 5.89, (1.804, 46.6)),
    (108.894, 7.18, None),  # 15
    (73.726, 6.76, (1.90366, 31.3)),
    (-185.255, 42.27, None),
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
