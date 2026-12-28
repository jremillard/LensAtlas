"""US11415813B2/example-4: camera lens, 16 elements, 80.11 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 80.11 / 2.9
HALF_FIELD = 15.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-530.713, 3.23, (1.95375, 32.3)),  # 1
    (-109.904, 0.27, None),
    (55.15, 4.13, (1.72916, 54.7)),
    (569.534, 2.24, None),
    (-133.308, 1.48, (1.84666, 23.8)),  # 5
    (44.47, 2.4, None),
    (65.506, 1.48, (1.963, 24.1)),
    (46.224, 4.67, (1.497, 81.5)),
    (-98.795, 1.46, None),
    (39.019, 3.16, (1.863, 41.5)),  # 10
    (283.687, 2.42, None),
    (-272.434, 1.17, (1.91082, 35.3)),
    (37.118, 2.38, None),
    (-126.26, 1.0, (1.883, 40.8)),
    (28.414, 3.74, (1.92286, 18.9)),  # 15
    (-10767.93, 19.21, None),
    (0.0, 1.48, None),  # 17: stop
    (90.766, 4.12, (1.72916, 54.7)),
    (-49.592, 0.2, None),
    (52.638, 6.2, (1.618, 63.4)),  # 20
    (-22.652, 1.73, (1.74077, 27.8)),
    (-66.439, 1.64, None),
    (-51.024, 4.39, (2.0033, 28.3)),
    (-22.059, 1.1, (1.726, 53.6)),
    (61.612, 25.35, None),  # 25
    (-19.244, 1.5, (1.92286, 18.9)),
    (-115.942, 1.85, None),
    (431.043, 6.44, (1.83481, 42.7)),
    (-36.89, 13.72, None),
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
