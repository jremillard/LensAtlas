"""US10254520B2/example-3: camera lens, 18 elements, 80 mm, f/4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 80 / 4.61
HALF_FIELD = 14.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (243.908, 6.26, (1.755, 52.34)),  # 1
    (-211.556, 1.0, (1.79504, 28.69)),
    (718.913, 0.1, None),
    (111.535, 4.424, (1.49782, 82.57)),
    (2560.718, 2.0, None),  # 5
    (674.846, 1.0, (1.804, 46.6)),
    (39.092, 3.227, None),
    (60.0, 2.0, (1.6727, 32.19)),
    (29.083, 5.961, (1.902, 25.26)),
    (64.76, 36.135, None),  # 10
    (268.628, 2.952, (1.72916, 54.61)),
    (-134.879, 27.783, None),
    (0.0, 2.569, None),  # 13: stop
    (-34.187, 7.22, (1.61266, 44.46)),
    (56.785, 1.572, None),  # 15
    (120.185, 3.59, (1.51742, 52.2)),
    (-35.826, 5.647, None),
    (103.298, 1.378, (1.804, 46.6)),
    (211.385, 0.1, None),
    (39.995, 6.407, (1.85026, 32.35)),  # 20
    (35.723, 1.719, None),
    (218.536, 3.153, (1.57957, 53.74)),
    (-37.405, 5.197, None),
    (-35.12, 1.0, (1.902, 25.26)),
    (-69.299, 0.1, None),  # 25
    (60.453, 4.946, (1.49782, 82.57)),
    (-48.385, 8.437, (1.80518, 25.45)),
    (-44.915, 10.165, None),
    (-139.3, 1.261, (1.7725, 49.62)),
    (32.746, 5.296, None),  # 30
    (-64.074, 2.623, (1.84666, 23.8)),
    (-46.215, 13.092, None),
    (37.231, 2.934, (1.66755, 41.87)),
    (46.426, 45.019282, None),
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
