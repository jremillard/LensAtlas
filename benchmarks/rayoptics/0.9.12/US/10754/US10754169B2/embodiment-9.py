"""US10754169B2/embodiment-9: telephoto lens, 11 elements, 50.19 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 50.19 / 1.86
HALF_FIELD = 10.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.273, 6.04, (1.6968, 55.5)),  # 1
    (1826.364, 0.15, None),
    (30.464, 3.08, (1.7725, 49.6)),
    (49.464, 2.74, None),
    (657.299, 1.2, (1.72151, 29.2)),  # 5
    (19.848, 9.72, None),
    (26.307, 3.42, (1.6968, 55.5)),
    (-1022.91, 1.85, None),
    (0.0, 2.15, None),  # 9: stop
    (2435.118, 0.8, (1.48749, 70.2)),  # 10
    (27.805, 3.89, None),
    (-35.291, 2.11, (1.92286, 20.9)),
    (-18.463, 0.8, (1.56732, 42.8)),
    (30.158, 2.88, None),
    (23.307, 9.52, (1.497, 81.5)),  # 15
    (-14.956, 1.0, (1.85478, 24.8)),
    (-42.64, 0.15, None),
    (46.598, 6.33, (1.90366, 31.3)),
    (-37.059, 5.81, None),
    (-20.51, 1.0, (1.72825, 28.5)),  # 20
    (-196.162, 9.99, None),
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
