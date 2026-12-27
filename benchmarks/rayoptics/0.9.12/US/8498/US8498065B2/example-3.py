"""US8498065B2/example-3: camera lens, 7 elements, 51.61 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.61 / 1.45
HALF_FIELD = 23.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.1431, 4.8, (1.882997, 40.76)),  # 1
    (389.5756, 0.3, None),
    (26.8932, 4.5, (2.00069, 25.46)),
    (44.9, 2.2, None),
    (57.4287, 2.0, (1.92286, 20.5)),  # 5
    (19.2263, 8.0, None),
    (0.0, 7.8, None),  # 7: stop
    (-18.6558, 1.8, (1.805181, 25.42)),
    (-114.6796, 6.0, (1.788001, 47.37)),
    (-30.1134, 0.3, None),  # 10
    (-114.9741, 6.0, (1.834807, 42.71)),
    (-34.5098, 0.1, None),
    (126.4714, 3.2, (1.804, 46.57)),
    (-161.9377, 38.478266, None),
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
