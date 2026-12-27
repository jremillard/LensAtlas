"""US8498065B2/example-6: camera lens, 7 elements, 51.6 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.6 / 2.1
HALF_FIELD = 25.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.0799, 4.0, (1.799516, 42.22)),  # 1
    (153.5021, 1.0, None),
    (25.0934, 2.0, (1.834807, 42.71)),
    (16.6855, 7.0, None),
    (17.7942, 2.5, (2.0196, 21.45)),  # 5
    (17.436, 8.0, None),
    (0.0, 9.0, None),  # 7: stop
    (-20.1623, 1.5, (1.86074, 23.06)),
    (-141.047, 8.0, (1.754999, 52.32)),
    (-24.1458, 1.0, None),  # 10
    (-82.3047, 4.5, (1.834807, 42.71)),
    (-39.2143, 0.5, None),
    (187.0181, 3.5, (1.804, 46.57)),
    (-161.9377, 55.968895, None),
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
