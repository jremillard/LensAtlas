"""US12736792B2/embodiment-3: microscope objective, 9 elements, 21 mm, f/1.3125. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 21 / 1.3125
HALF_FIELD = 4.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -9.468, None),  # 1: stop
    (-15.262, 1.253, (1.618, 63.41)),
    (21.128, 1.363, (2.0007, 25.43)),
    (71.236, 7.262, None),
    (-45.197, 15.331, (1.883, 40.85)),  # 5
    (-28.901, 0.1, None),
    (-284.756, 2.506, (1.8501, 30.06)),
    (40.447, 0.0, None),
    (40.447, 5.194, (1.5928, 68.34)),
    (-51.991, 4.845, None),  # 10
    (28.309, 10.5, (1.4378, 94.52)),
    (-38.266, 0.0, None),
    (-38.266, 1.0, (1.8467, 23.79)),
    (30.414, 0.0, None),
    (30.414, 2.654, (1.4565, 90.47)),  # 15
    (-58.062, 0.313, None),
    (28.951, 5.957, (1.946, 17.94)),
    (144.673, 32.725, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
