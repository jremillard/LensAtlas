"""US10281735B2/embodiment-5: camera lens, 9 elements, 36.04 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 36.04 / 1.4
HALF_FIELD = 20.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.5, (1.51633, 64.1)),  # 1
    (0.0, 0.5, None),
    (34.866, 3.5, (1.7725, 49.6)),
    (480.762, 0.15, None),
    (20.295, 3.58, (1.83481, 42.7)),  # 5
    (37.308, 0.92, None),
    (74.198, 1.65, (1.68893, 31.1)),
    (13.79, 5.97, None),
    (0.0, 4.54, None),  # 9: stop
    (-13.103, 1.56, (1.72825, 28.5)),  # 10
    (-90.888, 4.29, (1.59282, 68.6)),
    (-17.956, 0.15, None),
    (-195.138, 2.88, (1.883, 40.8)),
    (-26.616, 0.15, None),
    (40.874, 1.41, (1.804, 46.6)),  # 15
    (53.62, 1.8, None),
    (77.083, 2.97, (1.58913, 61.1)),
    (-43.43, 1.69, None),
    (-35.296, 1.06, (1.53172, 48.8)),
    (117.415, 18.3, None),  # 20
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
