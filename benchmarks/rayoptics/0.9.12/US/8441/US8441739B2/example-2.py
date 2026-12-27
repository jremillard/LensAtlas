"""US8441739B2/example-2: camera lens, 20 elements, 71.4 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 71.4 / 4.2
HALF_FIELD = 17.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (119.0272, 2.5, (1.850239, 32.28)),  # 1
    (68.7833, 8.8, (1.49782, 82.52)),
    (-1818.7811, 0.1, None),
    (64.3055, 8.5, (1.49782, 82.52)),
    (11508.865, 1.84, None),  # 5
    (-379.9571, 2.0, (1.834686, 41.78)),
    (41.3382, 5.2354, None),
    (-83.4183, 1.8, (1.496012, 70.17)),
    (41.6721, 4.8071, (1.84666, 23.78)),
    (-256.8116, 1.7266, None),  # 10
    (-64.7335, 1.8, (1.816, 46.62)),
    (299.1015, 25.924, None),
    (83.7734, 2.0, (1.834, 37.16)),
    (37.7766, 6.6162, (1.667767, 57.98)),
    (-74.3595, 16.066, None),  # 15
    (-41.1604, 2.5, (1.774638, 33.11)),
    (-32.5471, 2.0, (1.688932, 30.87)),
    (-54.8952, 12.762, None),
    (0.0, 0.0, None),  # 19: stop
    (45.9764, 4.6261, (1.718637, 51.17)),  # 20
    (-165.7976, 0.1, None),
    (31.4873, 4.5489, (1.49782, 82.52)),
    (-151.4615, 2.0, (1.85026, 32.35)),
    (34.3531, 14.215, None),
    (0.0, 2.0, None),  # 25
    (98.7847, 3.6116, (1.775455, 23.76)),
    (-36.5164, 1.6, (1.696797, 55.52)),
    (57.3439, 2.5204, None),
    (-222.2566, 1.6, (1.841287, 29.7)),
    (45.4216, 1.7957, None),  # 30
    (0.0, 1.5, None),
    (55.9523, 3.9, (1.512753, 64.87)),
    (-95.7605, 0.1, None),
    (70.3942, 3.9, (1.512367, 64.95)),
    (-128.2012, 5.0, None),  # 35
    (-32.2481, 1.9, (1.800999, 34.96)),
    (-48.1025, 52.859469, None),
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
