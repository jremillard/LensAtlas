"""Miniature camera lens, 6 elements, 5.88 mm. RayOptics 0.9.12.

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
EPD = 1.44276

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0201, -0.0084393, 0.013731, -0.024261, 0.021755, -0.011896, 0.0036046, -0.00044607),
    2: (97.713, -0.047433, 0.10747, -0.1001, 0.07262, -0.043307, 0.016063, -0.0024856),
    3: (-4.638, -0.065162, 0.073091, 0.032666, -0.049413, 0.0062046, 0.0013994, 0.0016088),
    4: (-0.1535, 0.0088388, -0.23213, 1.2838, -3.2303, 5.0182, -4.2059, 1.4413),
    6: (-0.386, -0.056504, -0.039414, 0.38597, -0.29225, 0.2541, -0.25592, 0.11155),
    7: (0.2742, -0.064066, -0.15504, 0.91546, -1.7113, 2.4373, -1.9575, 0.67713),
    8: (96.4057, -0.02931, 0.030508, -0.23349, 0.60361, -0.68613, 0.41244, -0.10712),
    9: (-1.1366, -0.0092641, -0.077007, 0.13347, -0.16499, 0.14442, -0.066491, 0.011892),
    10: (3.3582, -0.064202, 0.18319, -1.3221, 2.4458, -2.1906, 0.96758, -0.1671),
    11: (19.3121, 0.11944, -0.36848, 0.32879, -0.13981, 0.02771, -0.0014204, -0.00015485),
    12: (-55.771, 0.037005, -0.076181, 0.034597, -0.0024934, -0.0016659, 0.00041643, -2.9745e-05),
    13: (93.8415, -0.015392, -0.026573, 0.0049287, 0.0032651, -0.0011529, 0.00012741, -4.7118e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6904, 0.8162, 1.55),  # 1
    (-31.369, 0.0307, None),
    (8.1048, 0.21, 1.67),
    (2.4778, 0.2328, None),
    (0.0, 0.1906, None),  # 5
    (3.2006, 0.21, 1.55),
    (2.5168, 0.4084, None),
    (-16.5836, 0.3312, 1.65),
    (-4.4699, 0.8422, None),
    (-3.01, 0.217, 1.55),  # 10
    (-7.0314, 0.8348, None),
    (-4.2187, 0.2135, 1.55),
    (22.9826, 0.6178, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1249, None),  # 15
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
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
