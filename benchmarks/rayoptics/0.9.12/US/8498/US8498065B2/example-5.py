"""US8498065B2/example-5: camera lens, 8 elements, 51.61 mm, f/1.45. RayOptics 0.9.12.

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
HALF_FIELD = 23.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.5707, 4.6, (1.834807, 42.71)),  # 1
    (1079.5273, 0.1, None),
    (27.8402, 4.5, (1.90366, 31.31)),
    (48.9187, 2.0, None),
    (83.6288, 1.6, (1.805181, 25.42)),  # 5
    (20.602, 9.5, None),
    (0.0, 7.7, None),  # 7: stop
    (-19.6349, 1.8, (1.84666, 23.78)),
    (-36.0084, 6.0, (1.754999, 52.32)),
    (-28.9194, 0.2, None),  # 10
    (-100.0147, 4.5, (1.834807, 42.71)),
    (-35.2169, 0.1, None),
    (140.8843, 5.0, (2.0033, 28.27)),
    (-49.8565, 1.5, (1.92286, 18.9)),
    (-391.9566, 38.26443, None),  # 15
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
