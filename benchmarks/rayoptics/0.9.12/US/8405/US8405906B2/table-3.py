"""US8405906B2/table-3: camera lens, 18 elements, 71.4 mm, f/3.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 71.4 / 3.02
HALF_FIELD = 17.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.9995, 2.2, (1.84666, 23.78)),  # 1
    (84.7209, 10.0, (1.58913, 61.16)),
    (-834.212, 0.2, None),
    (117.08, 7.0, (1.5186, 69.98)),
    (678.4791, 3.67, None),  # 5
    (-1546.1457, 2.0, (1.816, 46.62)),
    (56.8411, 8.98, None),
    (-62.6006, 2.0, (1.7432, 49.31)),
    (56.2242, 6.73, (1.84666, 23.78)),
    (-404.4946, 45.46, None),  # 10
    (-205.668, 3.0, (1.84666, 23.78)),
    (-134.1959, 0.1, None),
    (135.3115, 8.69, (1.49782, 82.52)),
    (-49.3413, 2.0, (1.71736, 29.52)),
    (-91.3408, 32.22, None),  # 15
    (0.0, 1.0, None),  # 16: stop
    (43.801, 2.0, (1.79504, 28.54)),
    (30.3927, 7.39, (1.62299, 58.22)),
    (240.2602, 13.61, None),
    (39.4652, 5.65, (1.49782, 82.52)),  # 20
    (-746.3544, 3.0, None),
    (-283.5358, 3.25, (1.84666, 23.78)),
    (-48.1954, 2.0, (1.734, 51.48)),
    (40.8414, 4.2, None),
    (-143.8841, 2.0, (1.85026, 32.35)),  # 25
    (37.3475, 7.99, None),
    (-461.0082, 3.3, (1.58267, 46.47)),
    (-67.5637, 0.1, None),
    (52.9042, 4.62, (1.49782, 82.52)),
    (500.0, 17.34, None),  # 30
    (70.3832, 5.75, (1.49782, 82.52)),
    (-500.0, 42.139398, None),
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
