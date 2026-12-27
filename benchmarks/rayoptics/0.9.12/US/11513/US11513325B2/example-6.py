"""US11513325B2/example-6: wide-angle lens, 22 elements, -8.652 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = -8.652 / 2.49
HALF_FIELD = 51.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.4679, 4.0, (1.90366, 31.3)),  # 1
    (35.5031, 9.9999, None),
    (65.2926, 2.5, (1.72916, 54.7)),
    (21.1142, 4.5807, None),
    (29.1132, 2.0, (1.62041, 60.3)),  # 5
    (13.4168, 19.5594, None),
    (197.6848, 15.0, (1.497, 81.6)),
    (-26.2895, 0.2, None),
    (-2228.7527, 5.5731, (1.497, 81.6)),
    (-20.0252, 0.8684, None),  # 10
    (-20.5681, 2.0, (1.5927, 35.4)),
    (57.1925, 3.9803, None),
    (433.885, 8.4084, (1.497, 81.6)),
    (-27.3679, 19.5156, None),
    (65.8008, 15.5212, (1.497, 81.6)),  # 15
    (-65.8008, 0.2, None),
    (-94.6531, 2.5, (1.64769, 33.8)),
    (55.5801, 7.9665, None),
    (276.6258, 10.5127, (1.80809, 22.8)),
    (-69.4539, 0.2, None),  # 20
    (56.4044, 11.0, (1.80809, 22.8)),
    (520.6543, 28.515, None),
    (-94.1475, 5.0, (1.48749, 70.4)),
    (-41.6899, 0.2, None),
    (-50.8193, 2.0, (1.72825, 28.3)),  # 25
    (50.8193, 72.0357, None),
    (-26168.8248, 10.7921, (1.673, 38.3)),
    (-78.2008, 81.4968, None),
    (123.4489, 2.2, (1.48749, 70.2)),
    (67.1752, 10.0, None),  # 30
    (106.4133, 6.0, (1.5927, 35.4)),
    (-496.6774, 60.0, None),
    (0.0, 57.7349, None),  # 33: stop
    (143.6854, 2.2, (1.738, 32.3)),
    (65.8763, 3.6833, None),  # 35
    (103.1514, 10.2904, (1.4586, 90.2)),
    (-52.6152, 0.2, None),
    (-78.6375, 2.2, (1.738, 32.3)),
    (78.6375, 1.0772, None),
    (93.5262, 12.6812, (1.4586, 90.2)),  # 40
    (-46.5051, 1.0073, None),
    (-44.0359, 2.2, (1.738, 32.3)),
    (-68.5795, 0.2, None),
    (79.772, 8.0, (1.8042, 46.5)),
    (-376.983, 16.2, None),  # 45
    (0.0, 91.0, (1.5168, 64.2)),
    (0.0, 1.0, None),
    (0.0, 1.0, (1.47401, 65.4)),
    (0.0, 1.0, None),
    (0.0, 3.0, (1.50847, 61.2)),  # 50
    (0.0, 0.996976, None),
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
