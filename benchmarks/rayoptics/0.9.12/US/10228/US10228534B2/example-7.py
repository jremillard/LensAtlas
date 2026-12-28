"""US10228534B2/example-7: telephoto lens, 15 elements, 392.57 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 392.57 / 2.9
HALF_FIELD = 3.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (272.017, 15.63, (1.53172, 48.8)),  # 1
    (-661.466, 75.0, None),
    (161.777, 18.72, (1.43387, 95.1)),
    (-196.205, 0.2, None),
    (-199.53, 4.3, (1.738, 32.3)),  # 5
    (281.165, 0.5, None),
    (92.859, 12.89, (1.43387, 95.1)),
    (395.372, 50.0, None),
    (91.563, 6.68, (1.92286, 18.9)),
    (21270.468, 1.8, (1.85478, 24.8)),  # 10
    (53.19, 17.97, None),
    (0.0, 34.43, None),  # 12: stop
    (72.592, 5.63, (1.59522, 67.7)),
    (-269.274, 1.7, (1.51633, 64.1)),
    (189.489, 7.36, None),  # 15
    (133.885, 4.62, (1.84666, 23.8)),
    (-109.073, 1.71, (1.6516, 58.5)),
    (41.354, 3.05, None),
    (-76.188, 1.63, (1.883, 40.8)),
    (142.443, 11.01, None),  # 20
    (523.344, 5.91, (1.6134, 44.3)),
    (-41.876, 2.0, (1.69895, 30.1)),
    (-87.849, 17.3, None),
    (86.521, 9.2, (1.6134, 44.3)),
    (-70.765, 1.91, (1.80809, 22.8)),  # 25
    (-141.307, 60.0, None),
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
