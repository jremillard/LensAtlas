"""US11513325B2/example-4: wide-angle lens, 22 elements, -9.002 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = -9.002 / 2.49
HALF_FIELD = 45.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.2907, 3.5, (1.90366, 31.3)),  # 1
    (30.4627, 9.8736, None),
    (74.2312, 2.5, (1.8042, 46.5)),
    (20.1829, 4.0213, None),
    (27.5357, 2.0, (1.59349, 67)),  # 5
    (16.5929, 33.0314, None),
    (1306.6561, 2.5, (1.497, 81.6)),
    (-33.583, 5.2158, None),
    (163.2033, 5.0, (1.497, 81.6)),
    (-24.4991, 0.8772, None),  # 10
    (-25.3778, 2.0, (1.5927, 35.4)),
    (58.3979, 3.3992, None),
    (283.0726, 6.691, (1.497, 81.6)),
    (-29.8565, 24.4941, None),
    (60.1153, 13.6155, (1.497, 81.6)),  # 15
    (-60.1153, 0.3656, None),
    (-72.4751, 2.5, (1.64769, 33.8)),
    (53.4388, 7.9745, None),
    (251.5142, 9.5611, (1.80809, 22.8)),
    (-67.4823, 2.1032, None),  # 20
    (54.3681, 10.0, (1.80809, 22.8)),
    (456.193, 25.1331, None),
    (-95.9665, 5.0, (1.48749, 70.4)),
    (-40.635, 0.2954, None),
    (-47.8971, 2.0, (1.72825, 28.3)),  # 25
    (47.8971, 64.2537, None),
    (-1901.1433, 11.0, (1.673, 38.3)),
    (-70.9752, 87.2549, None),
    (129.521, 2.2, (1.48749, 70.4)),
    (69.3516, 6.4706, None),  # 30
    (106.6822, 6.0, (1.5927, 35.4)),
    (-404.6206, 59.1487, None),
    (0.0, 62.6265, None),  # 33: stop
    (137.5982, 2.2, (1.738, 32.3)),
    (67.9486, 3.5029, None),  # 35
    (107.8962, 9.2612, (1.4586, 90.2)),
    (-53.8145, 0.2, None),
    (-80.6117, 2.2, (1.738, 32.3)),
    (80.6117, 0.4, None),
    (90.3815, 11.2669, (1.4586, 90.2)),  # 40
    (-47.7429, 2.5096, None),
    (-44.2595, 2.2, (1.738, 32.3)),
    (-67.2888, 0.2, None),
    (73.0875, 8.0, (1.8042, 46.5)),
    (-1277.586, 16.3807, None),  # 45
    (0.0, 91.0, (1.5168, 64.2)),
    (0.0, 1.0, None),
    (0.0, 1.0, (1.47401, 65.4)),
    (0.0, 1.0, None),
    (0.0, 3.0, (1.50847, 61.2)),  # 50
    (0.0, 0.988977, None),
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
