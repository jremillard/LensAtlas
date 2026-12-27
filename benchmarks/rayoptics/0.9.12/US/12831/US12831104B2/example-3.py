"""US12831104B2/example-3: camera lens, 9 elements, 82.01 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 82.01 / 2.06
HALF_FIELD = 14.4845

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.5771, 5.35, (1.7725, 49.6)),  # 1
    (179.4303, 0.1, None),
    (40.3285, 4.836, (1.497, 81.61)),
    (129.0466, 0.1, None),
    (33.5684, 6.218, (1.456, 91.37)),  # 5
    (-229.0734, 1.0, (1.9004, 37.37)),
    (29.9047, 5.182, None),
    (0.0, 1.066, None),  # 8: stop
    (88.7347, 1.0, (1.4875, 70.23)),
    (33.2383, 17.056, None),  # 10
    (40.9864, 8.072, (1.713, 53.87)),
    (-66.9077, 1.148, None),
    (159.0319, 1.157, (1.5814, 40.75)),
    (37.2505, 6.369, None),
    (46.6687, 2.874, (1.859, 22.73)),  # 15
    (78.4005, 7.093, None),
    (-26.554, 3.0, (1.9037, 31.31)),
    (-63.6154, 15.803, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 0.994062, None),  # 20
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
