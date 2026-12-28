"""US10228534B2/example-13: telephoto lens, 17 elements, 488.82 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 488.82 / 4.1
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (163.339, 13.35, (1.5927, 35.3)),  # 1
    (943.811, 144.8, None),
    (104.653, 12.0, (1.43387, 95.1)),
    (-116.617, 0.15, None),
    (-117.086, 2.3, (1.85478, 24.8)),  # 5
    (80.844, 0.15, None),
    (77.117, 12.13, (1.43387, 95.1)),
    (-114.243, 0.15, None),
    (95.689, 3.57, (1.89286, 20.4)),
    (129.498, 4.81, None),  # 10
    (-174.822, 2.0, (1.48749, 70.2)),
    (146.631, 43.95, None),
    (107.088, 10.02, (1.64769, 33.8)),
    (-72.534, 2.2, (1.58913, 61.1)),
    (-4440.551, 2.95, None),  # 15
    (0.0, 8.01, None),  # 16: stop
    (702.56, 1.9, (1.84666, 23.8)),
    (47.597, 7.46, (1.6134, 44.3)),
    (-126.474, 19.15, None),
    (122.013, 3.76, (1.84666, 23.8)),  # 20
    (-71.635, 1.4, (1.76385, 48.5)),
    (34.538, 6.95, None),
    (-64.82, 1.4, (1.76385, 48.5)),
    (90.115, 2.28, None),
    (139.671, 9.08, (1.738, 32.3)),  # 25
    (-21.978, 1.7, (1.76385, 48.5)),
    (-232.122, 0.96, None),
    (78.499, 8.15, (1.738, 32.3)),
    (-47.55, 1.9, (1.89286, 20.4)),
    (-127.714, 82.5, None),  # 30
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
