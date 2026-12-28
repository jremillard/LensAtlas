"""US9557539B2/table-3: camera lens, 10 elements, 22 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 22 / 2.8
HALF_FIELD = 12.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.272, 1.0, (1.56384, 60.7)),  # 1
    (13.043, 3.631, None),
    (19.288, 3.399, (1.7725, 49.6)),
    (-41.615, 0.261, None),
    (13.95, 1.979, (1.7725, 49.6)),  # 5
    (18.983, 1.917, None),
    (-74.991, 1.0, (1.6134, 44.3)),
    (8.971, 3.21, None),
    (-8.275, 1.0, (1.6134, 44.3)),
    (32.585, 2.721, (1.497, 81.6)),  # 10
    (-12.389, 0.1, None),
    (71.065, 3.122, (1.43875, 95)),
    (-12.682, 0.1, None),
    (34.209, 3.012, (1.497, 81.6)),
    (-26.316, 1.8, None),  # 15
    (0.0, 2.586, None),  # 16: stop
    (47.168, 1.662, (1.65412, 39.7)),
    (15.387, 2.712, None),
    (24.367, 1.753, (1.816, 46.6)),
    (184.031, 12.78, None),  # 20
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 1.002974, None),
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
