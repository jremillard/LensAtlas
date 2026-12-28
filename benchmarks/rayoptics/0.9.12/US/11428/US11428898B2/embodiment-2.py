"""US11428898B2/embodiment-2: miniature camera lens, 6 elements, 3.316 mm, f/2.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.316 / 2.05
HALF_FIELD = 44.345

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (2.147, 0.397, (1.5445, 55.99)),
    (67.604, 0.141, None),
    (-41.208, 0.525, (1.5445, 55.99)),
    (-72.916, 0.06, None),  # 5
    (11.918, 0.21, (1.6613, 20.37)),
    (7.801, 0.274, None),
    (-3.532, 0.387, (1.5352, 56.09)),
    (-1.914, 0.157, None),
    (-0.778, 0.291, (1.6713, 19.24)),  # 10
    (-1.126, 0.03, None),
    (1.109, 0.929, (1.5352, 56.09)),
    (1.114, 1.028, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.9469, -6.1304e-02, -4.0868e-02, 1.0509e-01, -2.8125e-01, -3.1162e-01, 1.3189e+00, -1.03e+00),
    3: (-131.51, -4.5475e-02, -6.1469e-03, -1.424e-01, 1.5463e-01, -1.7601e-01, 1.7904e-01, -2.0825e-01),
    4: (-38.692, 1.1102e-02, -5.3787e-02, 1.8765e-01, -2.2794e-01, -9.8422e-01, 2.3632e+00, -1.6222e+00),
    5: (-100.2, -6.197e-02, -7.4525e-02, -1.9118e-02, 1.6674e-01, -3.1015e-01, 4.6615e-02, 8.5676e-02),
    6: (62.377, -1.6284e-01, -1.2613e-01, -4.5322e-02, 1.8182e-01, 7.1789e-02, -1.7879e-01, 8.808e-02),
    7: (-3.541, -5.6363e-02, -8.7109e-02, -1.5335e-02, 4.9841e-02, 2.9643e-02, -4.6021e-02, 3.5691e-02),
    8: (-12.057, -1.0436e-01, 3.5135e-02, -2.8253e-03, -6.1721e-02, -4.1238e-02, 7.8173e-02, -7.9118e-03),
    9: (1.3812, -1.0108e-01, 6.3085e-02, 2.0288e-02, 1.9441e-03, 8.0991e-03, 4.854e-03, -2.3642e-03),
    10: (-5.4553, -1.0071e-02, -2.6275e-03, 1.0629e-02, -1.168e-03, -5.8681e-03, -2.8163e-03, 1.4112e-03),
    11: (-4.0743, 4.751e-02, -1.6039e-02, -2.0731e-03, 2.0185e-04, 2.6622e-04, 8.6768e-05, 1.75e-05),
    12: (-7.4316, -6.6843e-02, 1.0243e-02, 1.2467e-04, -4.4387e-05, -6.0263e-06, -2.3387e-06, 3.8241e-07),
    13: (-4.5346, -3.6885e-02, 6.9733e-03, -9.6631e-04, 5.6827e-05, -1.2732e-07, -4.5271e-08, -8.0369e-09),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
