"""Miniature camera lens, 7 elements, 3.891 mm, f/2.18. RayOptics 0.9.12.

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
EPD = 1.78486

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.0491, -0.032377, -0.002333, -0.0010634, -0.044517, 0.048733, -0.019762, -0.0040128),
    3: (-2.3551, 0.013689, -0.053278, 0.0085087, 0.0059759, -0.027732, 0.0018566, 0.0014412),
    4: (-0.95722, -0.031303, 0.00062076, 0.023514, -0.019507, 0.0066004, 0.0026775, -0.0020482),
    5: (-202.87, -0.072076, 0.025106, -0.011002, 0.046169, -0.021658, 0.00028524, 0.00085369),
    6: (-16.462, -0.062032, 2.7809e-05, 0.040844, 0.0061652, -0.0099488, -0.0029049, -0.0018424),
    7: (-43.925, -0.06383, -0.011854, 0.0096793, 0.008776, 0.0056985, -0.0058498, 0.00914),
    8: (10.421, -0.10348, -0.0040993, -0.0025883, 0.0011968, 0.001319, 0.0057949, -0.00028057),
    9: (-0.92286, -0.074127, 0.024561, -0.0091172, 0.0027044, 0.00060596, -0.00043061, -3.3719e-05),
    10: (2.8237, -0.0010963, 0.020709, -0.0038725, 0.00025505, -0.00031673, -9.8779e-06, 3.9194e-05),
    11: (-4.6823, -0.057652, 0.036932, -0.0039497, -0.0004445, -2.4122e-05, 2.29e-05, 1.0247e-05),
    12: (0.0, -0.028593, 0.0011337, 0.0003352, 1.139e-05, -9.6441e-06, -4.1468e-07, 2.6036e-07),
    13: (-2.2316, -0.018606, -0.0028459, 0.00054257, -7.8899e-05, -1.1873e-06, 3.5332e-07, 7.7882e-08),
    14: (-4.9235, -0.034838, 0.0033169, -0.00024325, 2.7548e-05, 4.5311e-06, -8.2541e-07, 1.1533e-08),
    15: (-4.8137, -0.037911, 0.0043456, 4.6401e-05, -1.1825e-05, -3.7652e-06, 4.383e-07, -1.8982e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.297, 0.095, 1.6509),  # 1
    (0.0, 0.115, 1.6509),  # 2: stop
    (1.038, 0.093, None),
    (1.668, 0.549, 1.5352),
    (9.126, 0.109, None),  # 5
    (3.607, 0.315, 1.5352),
    (7.16, 0.396, None),
    (-4.948, 0.559, 1.8211),
    (-10.147, 0.458, None),
    (-3.853, 0.55, 1.729),  # 10
    (-1.171, 0.03, None),
    (7.999, 0.356, 1.5352),
    (2.899, 0.05, None),
    (2.107, 0.25, 1.6509),
    (0.952, 0.726, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 17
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
lens = build(ROWS, angle=37.395)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
