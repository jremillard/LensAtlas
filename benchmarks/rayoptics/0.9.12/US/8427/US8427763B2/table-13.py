"""US8427763B2/table-13: camera lens, 9 elements, 32 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 1.24
HALF_FIELD = 14.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.657, 5.5, (1.59319, 67.87)),  # 1
    (329.892, 0.3, None),
    (22.5026, 4.3, (1.59319, 67.87)),
    (63.9805, 0.2, None),
    (21.4046, 5.1, (1.816, 46.63)),  # 5
    (21.5939, 1.3, None),
    (57.8235, 1.3, (1.6727, 32.11)),
    (10.5445, 4.9, None),
    (0.0, 4.0, None),  # 9: stop
    (-11.274, 1.3, (1.69895, 30.13)),  # 10
    (56.3778, 4.35, (1.883, 40.77)),
    (-19.0149, 0.15, None),
    (585.3078, 2.85, (1.755, 52.29)),
    (-33.361, 1.2, None),
    (40.4389, 4.3, (1.883, 40.77)),  # 15
    (-29.4995, 1.4, (1.76182, 26.56)),
    (880.5274, 5.1894, None),
    (0.0, 0.5, (1.5168, 64.12)),
    (0.0, 4.6, None),
    (0.0, 1.87, (1.5168, 64.12)),  # 20
    (0.0, 0.3, None),
    (0.0, 0.7, (1.5168, 64.12)),
    (0.0, 0.515986, None),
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
