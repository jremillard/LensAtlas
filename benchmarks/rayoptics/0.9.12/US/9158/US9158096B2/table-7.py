"""US9158096B2/table-7: telephoto lens, 10 elements, 44.8 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 44.8 / 1.8
HALF_FIELD = 6.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.937, 1.0, (1.816, 46.6)),  # 1
    (20.952, 0.353, None),
    (21.681, 6.007, (1.48749, 70.4)),
    (-731.612, 0.2, None),
    (26.806, 3.62, (1.497, 81.6)),  # 5
    (76.588, 0.2, None),
    (15.104, 6.598, (1.497, 81.6)),
    (24814.531, 1.952, None),
    (695.831, 1.0, (1.60342, 38)),
    (9.972, 2.959, None),  # 10
    (13.841, 2.68, (1.7725, 49.6)),
    (88.709, 2.0, None),
    (51.14, 1.957, (1.84666, 23.8)),
    (-18.273, 0.968, (1.8061, 40.7)),
    (9.042, 3.631, None),  # 15
    (0.0, 1.886, None),  # 16: stop
    (-192.643, 0.8, (1.72825, 28.3)),
    (14.243, 2.025, (1.744, 44.9)),
    (-23.149, 7.5, None),
    (0.0, 1.1, (1.51633, 64.1)),  # 20
    (0.0, 2.335766, None),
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
