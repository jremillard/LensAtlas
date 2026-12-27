"""US8498065B2/table-1: camera lens, 7 elements, 51.61 mm, f/1.45. RayOptics 0.9.12.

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
HALF_FIELD = 23.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.1028, 5.2, (1.834807, 42.71)),  # 1
    (421.6037, 0.1, None),
    (26.6848, 4.5, (2.0033, 28.27)),
    (42.4965, 1.8, None),
    (55.6668, 2.0, (1.80809, 22.79)),  # 5
    (18.6474, 9.3, None),
    (0.0, 7.7, None),  # 7: stop
    (-18.7111, 1.8, (1.84666, 23.78)),
    (-64.8673, 6.0, (1.788001, 47.37)),
    (-29.0381, 0.2, None),  # 10
    (-90.5334, 5.5, (1.834807, 42.71)),
    (-33.0755, 0.1, None),
    (114.253, 3.0, (1.772499, 49.6)),
    (-161.9377, 38.464326, None),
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
