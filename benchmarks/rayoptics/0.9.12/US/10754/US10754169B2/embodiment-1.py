"""US10754169B2/embodiment-1: telephoto lens, 12 elements, 133.33 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 133.33 / 2.06
HALF_FIELD = 9.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.363, 7.8, (1.48749, 70.2)),  # 1
    (449.97, 0.15, None),
    (52.309, 11.1, (1.497, 81.5)),
    (469.993, 0.15, None),
    (54.389, 4.78, (1.91082, 35.3)),  # 5
    (84.133, 5.53, None),
    (257.056, 2.4, (1.738, 32.3)),
    (30.548, 28.16, None),
    (84.995, 1.2, (1.673, 38.1)),
    (25.353, 6.98, (1.76385, 48.5)),  # 10
    (263.626, 2.5, None),
    (0.0, 1.5, None),  # 12: stop
    (158.284, 1.0, (1.6935, 53.2)),
    (39.128, 4.29, None),
    (-58.093, 4.89, (1.80809, 22.8)),  # 15
    (-22.336, 1.0, (1.72047, 34.7)),
    (274.565, 8.42, None),
    (144.993, 7.23, (1.58913, 61.1)),
    (-35.084, 1.2, (1.80518, 25.4)),
    (-57.695, 0.54, None),  # 20
    (99.907, 4.21, (1.804, 46.6)),
    (-1041.667, 54.0, None),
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
