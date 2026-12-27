"""US9625689B2/example-4: camera lens, 15 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 24.7 / 1.44
HALF_FIELD = 41.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70.26, 2.4, (1.741, 52.67)),  # 1
    (28.526, 11.93, None),
    (8844.268, 2.1, (1.7725, 49.6)),
    (50.722, 0.2, (1.55389, 38.09)),
    (41.921, 12.5, None),  # 5
    (298.509, 2.27, (1.7552, 27.58)),
    (88.204, 7.5, (1.74397, 44.85)),
    (-82.134, 0.2, None),
    (62.241, 5.5, (1.7725, 49.61)),
    (-737.077, 5.0, None),  # 10
    (-96.957, 1.3, (1.58313, 59.38)),
    (44.004, 3.72, (1.834, 37.16)),
    (128.781, 6.3, None),
    (47.455, 3.03, (1.6968, 55.52)),
    (90.837, 0.2, None),  # 15
    (33.07, 5.62, (1.68692, 55)),
    (-440.765, 0.2, None),
    (66.442, 1.3, (1.6398, 34.56)),
    (23.078, 5.0, None),
    (0.0, 8.45, None),  # 20: stop
    (-20.977, 1.3, (1.78472, 25.68)),
    (51.753, 4.09, (1.7725, 49.6)),
    (-48.262, 1.07, None),
    (362.304, 5.96, (1.741, 52.67)),
    (-34.691, 0.2, None),  # 25
    (-49.773, 4.51, (1.7725, 49.61)),
    (-28.781, 31.464394, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.9584, -3.0161e-06, -1.3095e-10, -1.5079e-12),
    23: (-24.2087, -6.2104e-06, 1.0163e-07, -1.8157e-10),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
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
