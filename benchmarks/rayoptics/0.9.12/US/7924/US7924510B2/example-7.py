"""US7924510B2/example-7: camera lens, 6 elements, 5.72 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-18.3554, 0.64931, (1.7725, 49.6)),  # 1
    (5.719, 1.70493, None),
    (28.7135, 3.89585, (1.801, 35)),
    (-11.6287, 0.16985, None),
    (0.0, 0.0, None),  # 5: stop
    (7.7658, 3.62302, (1.755, 52.3)),
    (-12.8605, 1.33389, None),
    (-7.6813, 0.66463, (1.92286, 18.9)),
    (8.0697, 0.75476, None),
    (-17.3973, 1.98121, (1.83481, 42.7)),  # 10
    (-6.9902, 0.10087, None),
    (10.2018, 2.42882, (1.804, 46.6)),
    (-24.0046, 5.738022, None),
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
