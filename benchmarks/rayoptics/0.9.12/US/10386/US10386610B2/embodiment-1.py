"""Miniature camera lens, 6 elements, 4.187 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.90318

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.43167, 0.003768, -0.012576, -0.018108, 0.0090779, 0.00076676, 0.0092605, -0.019775),
    3: (-3.5511, -0.1453, 0.092446, -0.024078, -0.02265, 0.010235, -0.0019402, -0.0096836),
    4: (10.246, -0.17063, 0.17401, -0.058986, -0.01945, 0.014556, 0.012389, -0.014409),
    5: (4.6291, -0.055168, 0.075313, -0.026728, 0.018386, -0.0304, 0.04359, -0.026197),
    6: (0.0, -0.056591, 0.0012341, -0.014928, -0.018137, 0.028939, -0.023282, 0.011554),
    7: (-2.9304, -0.065469, -0.022515, 0.0020478, 0.00244, -0.013988, 0.0088783, -0.0015171),
    8: (-47.703, -0.12326, 0.071317, -0.013886, -0.00011006, 0.0025082, -0.0012728, 0.00016136),
    9: (1.6336, -0.12265, 0.060312, -0.00097547, -0.0021256, -0.00033075, 0.00011049, -3.8642e-07),
    10: (-4.1431, -0.062067, 0.0025019, -0.0007437, -0.0011372, 0.00057258, -0.00018646, 2.4761e-05),
    11: (0.0, 0.039644, -0.032272, 0.0089758, -0.0015501, 0.00017882, -1.563e-05, 9.1289e-07),
    12: (-1.6454, 0.022748, -0.015547, 0.0058386, -0.00098725, 8.9942e-05, -4.2333e-06, 6.9825e-08),
    13: (-384.1, 0.0067307, -0.0082422, 0.0026576, -0.00051127, 5.2708e-05, -2.6678e-06, 5.7305e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.83, 0.2, 1.5439),  # 1
    (0.0, 0.247, 1.5439),  # 2: stop
    (5.449, 0.095, None),
    (6.028, 0.421, 1.6448),
    (3.139, 0.314, None),  # 5
    (10.382, 0.6, 1.5439),
    (-5.099, 0.268, None),
    (-4.845, 0.315, 1.7174),
    (-11.274, 0.302, None),
    (2.765, 0.549, 1.5352),  # 10
    (-30.455, 0.848, None),
    (-1.309, 0.248, 1.5352),
    (-16.064, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.129, None),  # 15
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
lens = build(ROWS, angle=42.66)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
