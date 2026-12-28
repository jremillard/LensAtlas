"""US10754169B2/embodiment-6: telephoto lens, 13 elements, 133.33 mm, f/2.06. RayOptics 0.9.12.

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
    (141.813, 4.48, (1.48749, 70.2)),  # 1
    (491.458, 0.15, None),
    (56.484, 10.55, (1.497, 81.5)),
    (381.471, 0.15, None),
    (54.999, 5.71, (1.91082, 35.3)),  # 5
    (96.809, 5.85, None),
    (190.264, 2.4, (1.738, 32.3)),
    (33.171, 30.83, None),
    (102.541, 1.2, (1.62588, 35.7)),
    (31.268, 6.83, (1.7725, 49.6)),  # 10
    (269.228, 3.57, None),
    (0.0, 1.5, None),  # 12: stop
    (65.441, 3.43, (1.883, 40.8)),
    (246.305, 2.0, None),
    (168.998, 1.0, (1.883, 40.8)),  # 15
    (32.232, 5.22, None),
    (-40.462, 5.07, (1.80809, 22.8)),
    (-18.896, 1.0, (1.72047, 34.7)),
    (114.908, 2.46, None),
    (83.409, 9.28, (1.60311, 60.6)),  # 20
    (-24.529, 1.2, (1.84666, 23.8)),
    (-40.723, 0.15, None),
    (104.186, 4.12, (1.84666, 23.9)),
    (-900.15, 53.95, None),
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
