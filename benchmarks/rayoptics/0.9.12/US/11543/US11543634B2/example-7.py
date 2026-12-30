"""Miniature camera lens, 7 elements, 6.24 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.27979

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0085, -0.0016401, -0.0020722, 0.0023497, -0.0019702, 0.00029048, 0.00060492, -0.00048518, 0.00014906, -1.7936e-05),
    3: (99.0, -0.063176, 0.15452, -0.22493, 0.22616, -0.15297, 0.067568, -0.018622, 0.0028963, -0.00019324),
    4: (37.9874, -0.077659, 0.17061, -0.27166, 0.2944, -0.20058, 0.083098, -0.019473, 0.0021122, -4.1415e-05),
    5: (0.6039, -0.20781, 0.51613, -1.0804, 1.0033, -0.045655, -0.65632, 0.53237, -0.17509, 0.021355),
    6: (-0.047, -0.24173, 0.50474, -0.80422, 0.058578, 1.6206, -2.3463, 1.521, -0.48539, 0.061823),
    7: (-1.9836, -0.049084, 0.1085, 0.049097, -0.58378, 1.352, -1.4987, 0.8603, -0.2313, 0.018942),
    8: (-16.8912, -0.013387, 0.023284, 0.18253, -0.61443, 1.2718, -1.5894, 1.1865, -0.48914, 0.086487),
    9: (-5.7096, -0.044438, 0.022246, 0.20691, -0.74328, 1.6305, -2.2533, 1.9226, -0.92608, 0.19408),
    10: (99.0, -0.097218, -0.20857, 1.239, -4.1985, 8.6137, -11.089, 8.7323, -3.8569, 0.73169),
    11: (99.0, -0.14913, 0.06713, 0.014035, -0.36665, 0.87424, -1.0788, 0.75855, -0.28972, 0.046919),
    12: (-50.2248, -0.20459, 0.15367, -0.44696, 0.73644, -0.8366, 0.63763, -0.29418, 0.073215, -0.0075192),
    13: (-87.8996, -0.12781, -0.032505, 0.073814, -0.10114, 0.085691, -0.036616, 0.0076093, -0.00062961, 1.9877e-06),
    14: (2.5133, -0.32759, 0.41964, -0.40259, 0.30643, -0.16442, 0.057553, -0.012361, 0.001475, -7.4923e-05),
    15: (99.0, -0.31596, 0.34075, -0.29579, 0.19824, -0.093792, 0.029284, -0.0057032, 0.00062633, -2.9524e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.862, 0.8946, 1.55),  # 1
    (0.0, 0.3026, 1.55),  # 2: stop
    (822.0895, 0.0319, None),
    (11.0665, 0.2412, 1.67),
    (2.198, 0.03, None),  # 5
    (1.9208, 0.2608, 1.65),
    (2.2078, 0.3892, None),
    (3.49, 0.2949, 1.55),
    (3.51, 0.5502, None),
    (-63.0, 0.3526, 1.67),  # 10
    (-64.0, 0.5106, None),
    (3.7412, 0.3007, 1.55),
    (3.5943, 0.5161, None),
    (-4.603, 0.4843, 1.54),
    (35.6997, 0.392, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2981, None),  # 17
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
lens = build(ROWS, angle=23.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
