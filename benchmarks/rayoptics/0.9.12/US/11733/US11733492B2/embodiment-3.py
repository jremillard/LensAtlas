"""Wide-angle lens, 7 elements, 4.454 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.34421

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.72469, 0.042523, -0.015007, 0.010482, -0.005088, 0.0017411, -0.00040598, 6.14e-05, -5.4009e-06, 2.0967e-07),
    3: (0.60303, 0.053263, -0.018359, 0.01692, -0.012451, 0.0071501, -0.0028842, 0.00075646, -0.00011432, 7.5693e-06),
    4: (0.22545, -0.020052, 0.017232, -0.030511, 0.050709, -0.058284, 0.043418, -0.02005, 0.0051859, -0.00057038),
    5: (-1.3072, -0.050594, 0.043483, -0.082395, 0.16745, -0.2497, 0.24025, -0.14079, 0.045628, -0.006258),
    7: (-150.0, -0.01499, -0.028269, 0.080682, -0.17301, 0.23295, -0.20113, 0.10654, -0.031586, 0.0039947),
    8: (-6.0568, -0.056178, -0.0048715, 0.031346, -0.051062, 0.047621, -0.029204, 0.011254, -0.002463, 0.00023185),
    9: (2.9979, -0.11722, 0.040393, -0.0076615, -0.0034413, 0.014883, -0.017877, 0.0095614, -0.0023767, 0.00023005),
    10: (150.0, -0.091512, 0.068687, -0.068871, 0.05106, -0.024724, 0.0075438, -0.0014052, 0.00014715, -6.5809e-06),
    11: (13.872, 0.0022796, 0.048479, -0.06481, 0.042378, -0.01721, 0.0045444, -0.00076805, 7.5753e-05, -3.2943e-06),
    12: (25.014, -0.1497, 0.11975, -0.065393, 0.024522, -0.0062971, 0.0011115, -0.00013048, 9.2091e-06, -2.9435e-07),
    13: (-7.0595, 0.012394, 0.0037774, -0.016033, 0.0087034, -0.0025001, 0.00043328, -4.5072e-05, 2.5745e-06, -6.1733e-08),
    14: (-150.0, 0.15466, -0.10045, 0.033864, -0.0073595, 0.0010721, -0.00010367, 6.3553e-06, -2.2283e-07, 3.3969e-09),
    15: (-2.8485, -0.1105, 0.020362, -0.0006618, -0.00029794, 5.3726e-05, -4.4047e-06, 1.9995e-07, -4.8561e-09, 4.9282e-11),
    16: (-2.6608, -0.08376, 0.025519, -0.0049285, 0.00063671, -5.5799e-05, 3.2691e-06, -1.2218e-07, 2.6259e-09, -2.4644e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.185, None),  # 1
    (-3.413, 0.461, 1.5444),
    (-3.248, 0.03, None),
    (2.358, 0.545, 1.5444),
    (4.3, 0.149, None),  # 5
    (0.0, 0.348, None),  # 6: stop
    (110.605, 1.04, 1.5444),
    (-3.697, 0.376, None),
    (-3.335, 0.522, 1.67),
    (58.329, 0.3, None),  # 10
    (-10.542, 0.778, 1.5661),
    (-13.026, 0.03, None),
    (2.485, 0.7, 1.5346),
    (-304.846, 0.218, None),
    (1.515, 0.55, 1.5346),  # 15
    (1.004, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.572, None),  # 18
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=47.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
