"""Miniature camera lens, 6 elements, 8.52 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.87883

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.001355105, -0.001768674, 0.001059017, -0.0002168198, -6.798243e-06, -6.113038e-06, 4.467841e-06, 5.361593e-07, -2.952544e-07),
    3: (0.0, -0.09797409, 0.3334359, -0.4899161, 0.4423636, -0.2579866, 0.09788493, -0.02340938, 0.003205623, -0.0001914175),
    4: (0.0, -0.1739604, 0.5632463, -0.8667104, 0.829155, -0.5118246, 0.2060339, -0.05243798, 0.007633144, -0.0004794493),
    5: (0.0, -0.06758144, 0.3101591, -0.4198441, 0.2427545, 0.07809869, -0.2105068, 0.1407805, -0.04500452, 0.005837077),
    6: (0.0, 0.02767478, 0.1255964, -0.2255538, 0.08570056, 0.2742256, -0.405482, 0.2382776, -0.06294112, 0.005099242),
    7: (0.0, -0.03219821, 0.1237755, -0.1893732, -0.2412849, 1.557741, -2.615251, 2.212134, -0.9592176, 0.1666827),
    8: (0.0, -0.03611356, -0.06457191, 0.5961301, -1.966157, 4.315867, -5.971677, 5.004747, -2.326397, 0.4592638),
    9: (0.0, -0.06546105, 0.7792336, -4.332785, 15.43132, -34.09997, 47.4742, -40.48819, 19.31294, -3.9402),
    10: (0.0, 0.01312439, -0.03368385, 0.01629967, 0.01166136, -0.01650791, 0.008366689, -0.002193626, 0.0002945171, -1.603394e-05),
    11: (-1.0, 0.07957217, -0.1457823, 0.1115573, -0.05587786, 0.02066506, -0.005763605, 0.001105736, -0.0001236683, 5.910896e-06),
    12: (-1.0, 0.04665122, -0.07985356, 0.05261129, -0.02403601, 0.009382848, -0.003017761, 0.0006519138, -7.814628e-05, 3.874142e-06),
    13: (0.0, -0.008236069, -0.01005658, 0.01111595, -0.008429528, 0.004224157, -0.001305856, 0.000237438, -2.329908e-05, 9.559453e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8995, None),  # 1
    (2.2871, 1.3693, 1.544),
    (-15.3383, 0.0584, None),
    (18.8279, 0.3, 1.671),
    (6.4894, 0.4083, None),  # 5
    (9.9497, 0.3141, 1.535),
    (3.4425, 0.5035, None),
    (4.2718, 0.2874, 1.671),
    (2.9246, 1.8028, None),
    (-3.4563, 0.4251, 1.535),  # 10
    (0.0, 0.1281, None),
    (0.0, 0.922, 1.671),
    (-5.5101, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.4689, None),  # 15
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
lens = build(ROWS, angle=16.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
