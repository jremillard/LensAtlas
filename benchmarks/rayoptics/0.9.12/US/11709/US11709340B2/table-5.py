"""Miniature camera lens, 7 elements, 2.88 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.5685

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.063061, -0.036537, 0.051991, -0.053927, 0.038082, -0.017882, 0.005301, -0.00089595, 6.5149e-05),
    2: (0.0, 0.099351, -0.062836, 0.29999, -0.73105, 1.0875, -0.9992, 0.55344, -0.16875, 0.021559),
    3: (0.0, -0.052332, 0.066296, -0.05965, -0.027894, 0.15263, -0.19465, 0.12571, -0.041965, 0.0057417),
    4: (0.0, -0.14219, 0.088831, -0.37042, 1.3607, -2.9619, 3.6416, -2.3425, 0.61923, 0.0),
    6: (0.0, -0.045499, 0.034041, -0.27919, 0.80807, -1.5508, 1.8901, -1.3865, 0.55499, -0.090179),
    7: (0.0, -0.023611, -0.20352, 0.80875, -2.2881, 4.0171, -4.4314, 3.0044, -1.1468, 0.18932),
    8: (0.0, -0.14901, 0.13709, -0.32242, 0.83877, -1.3935, 1.4778, -0.95082, 0.33262, -0.048194),
    9: (0.0, 0.06962, -0.63253, 1.1689, -1.3512, 1.1249, -0.65458, 0.24916, -0.056088, 0.0057519),
    10: (0.0, 0.25332, -0.54079, 0.68591, -0.6218, 0.40505, -0.18582, 0.05671, -0.010281, 0.00083253),
    11: (0.0, 0.043276, 0.0049606, 0.010402, -0.082108, 0.098489, -0.057728, 0.018733, -0.003204, 0.0002248),
    12: (-1.0, -0.033656, -0.1183, 0.072943, 0.0047151, -0.040169, 0.026939, -0.0083631, 0.0012887, -7.9623e-05),
    13: (-1.0, 0.037524, -0.19825, 0.18073, -0.1032, 0.037108, -0.0081414, 0.0010461, -7.165e-05, 1.9961e-06),
    14: (-1.0, -0.25249, 0.083115, -0.025698, 0.010365, -0.0030607, 0.00054127, -5.5685e-05, 3.1058e-06, -7.2991e-08),
    15: (-1.0, -0.22204, 0.10324, -0.03983, 0.011172, -0.0020872, 0.00024874, -1.8074e-05, 7.2817e-07, -1.2453e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-446.4209, 0.5, 1.68),  # 1
    (73.3978, 0.2116, None),
    (1.9914, 0.3838, 1.55),
    (1.8361, 0.1596, None),
    (0.0, 0.0324, None),  # 5
    (2.8278, 0.7148, 1.55),
    (-5.2613, 0.3311, None),
    (-2.832, 0.3467, 1.68),
    (-7.7167, 0.0833, None),
    (5.831, 0.5348, 1.55),  # 10
    (-6.7306, 0.1552, None),
    (1.6041, 0.3102, 1.67),
    (2.1212, 0.3502, None),
    (2.1354, 0.3927, 1.54),
    (1.3762, 0.7596, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.0964, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=44.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
