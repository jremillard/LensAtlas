"""US8498065B2/example-2: camera lens, 7 elements, 51.61 mm, f/1.45. RayOptics 0.9.12.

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
HALF_FIELD = 23.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.2387, 6.0, (1.834807, 42.71)),  # 1
    (565.2751, 0.1, None),
    (28.1185, 4.4, (2.00069, 25.46)),
    (45.6886, 1.5, None),
    (78.8809, 2.0, (1.86074, 23.06)),  # 5
    (19.8082, 9.3, None),
    (0.0, 7.7, None),  # 7: stop
    (-19.2024, 1.8, (1.805181, 25.42)),
    (-125.5269, 6.0, (1.788001, 47.37)),
    (-29.9331, 0.2, None),  # 10
    (-92.9638, 5.5, (1.834807, 42.71)),
    (-33.8967, 0.1, None),
    (112.4183, 3.3, (1.772499, 49.6)),
    (-161.9377, 38.487429, None),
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
