"""US8498065B2/example-8: camera lens, 7 elements, 51.62 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.62 / 1.44
HALF_FIELD = 23.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.9292, 5.2, (1.834807, 42.71)),  # 1
    (250.9282, 0.1, None),
    (25.5456, 4.5, (2.0033, 28.27)),
    (37.7633, 1.8, None),
    (40.4696, 2.0, (1.80809, 22.79)),  # 5
    (17.5981, 9.3, None),
    (0.0, 7.7, None),  # 7: stop
    (-17.8081, 1.8, (1.84666, 23.78)),
    (-205.7528, 6.0, (1.788001, 47.37)),
    (-27.6209, 0.2, None),  # 10
    (-110.8983, 5.5, (1.804, 46.57)),
    (-31.7495, 0.1, None),
    (136.7328, 3.0, (2.0033, 28.27)),
    (-375.0666, 38.930277, None),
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
