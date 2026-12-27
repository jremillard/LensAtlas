"""US8405906B2/table-1: camera lens, 18 elements, 71.4 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 71.4 / 2.83
HALF_FIELD = 17.345

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.3046, 2.2, (1.84666, 23.78)),  # 1
    (84.6206, 10.0, (1.58913, 61.16)),
    (-768.6706, 0.2, None),
    (112.2198, 7.0, (1.5186, 69.98)),
    (760.7104, 7.11, None),  # 5
    (-797.8831, 2.0, (1.816, 46.62)),
    (56.9896, 8.07, None),
    (-63.7893, 2.0, (1.7432, 49.31)),
    (53.4139, 6.51, (1.84666, 23.78)),
    (-576.4232, 45.43, None),  # 10
    (-394.375, 3.0, (1.84666, 23.78)),
    (-207.4593, 0.1, None),
    (145.4412, 8.71, (1.49782, 82.52)),
    (-46.1432, 2.0, (1.71736, 29.52)),
    (-82.4451, 27.71, None),  # 15
    (0.0, 1.0, None),  # 16: stop
    (61.2996, 5.88, (1.62299, 58.22)),
    (-189.9183, 2.0, (1.69895, 30.13)),
    (6085.4791, 6.65, None),
    (44.1247, 7.96, (1.49782, 82.52)),  # 20
    (240.1185, 4.5, None),
    (-393.4342, 7.0, (1.84666, 23.78)),
    (-55.6644, 2.0, (1.6228, 57.03)),
    (39.7431, 4.72, None),
    (-83.3602, 2.0, (1.84666, 23.78)),  # 25
    (48.9943, 3.82, None),
    (427.3471, 4.12, (1.61293, 36.96)),
    (-51.6607, 0.1, None),
    (146.5531, 2.0, (1.49782, 82.52)),
    (218.9414, 24.35, None),  # 30
    (53.4574, 7.33, (1.49782, 82.52)),
    (-500.0, 42.110991, None),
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
