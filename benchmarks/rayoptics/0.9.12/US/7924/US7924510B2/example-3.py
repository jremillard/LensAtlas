"""US7924510B2/example-3: camera lens, 6 elements, 5.75 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.75 / 1.5
HALF_FIELD = 27.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-17.1056, 0.67781, (1.84016, 42.7)),  # 1
    (7.1362, 2.60612, None),
    (16.1261, 3.60477, (1.83285, 44.6)),
    (-10.4906, 0.10641, None),
    (7.0738, 2.01853, (1.72679, 55.1)),  # 5
    (17.156, 2.05918, None),
    (0.0, 0.43205, None),  # 7: stop
    (-8.9674, 0.6, (1.92286, 18.9)),
    (8.9674, 0.44244, None),
    (-361.47, 2.50568, (1.84851, 43.1)),  # 10
    (-7.5521, 0.1, None),
    (8.8441, 2.55015, (1.74074, 5.39)),
    (-36.6385, 5.236412, None),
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
