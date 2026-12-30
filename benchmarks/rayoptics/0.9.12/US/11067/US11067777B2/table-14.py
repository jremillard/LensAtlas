"""Miniature camera lens, 7 elements, 1.96 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0271

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-19.9598, 0.0013013, -0.0001015, -1.7147e-05, 1.843e-06, -3.565e-08),
    2: (-0.7745, -0.0061944, 0.008245, 0.00020009, 0.0002784, 2.1724e-05),
    3: (0.1275, -0.0062314, -0.0084729, -0.00029402, -0.010198, 0.0),
    4: (0.9737, 0.0081083, -0.0060864, -0.01655, -0.010049, 0.0),
    5: (11.2519, -0.0080627, -0.016659, -0.022009, 0.0072314, 0.0),
    6: (-99.0, 0.0097102, -0.011795, 0.0016332, -0.0057846, 0.0),
    8: (0.9178, -0.0051656, 0.0051068, 0.0, 0.0, 0.0),
    9: (1.2462, -0.022658, 0.019385, 0.014603, -0.0043979, 0.0),
    10: (-89.8161, -0.11465, 0.030088, -0.017076, -0.0086024, 0.0),
    11: (-21.5204, -0.074125, 0.056391, -0.025243, 0.0042959, 0.0),
    12: (-99.0, -0.019645, 0.0060441, 0.0017482, -0.0011726, 0.0),
    13: (-3.3309, -0.0095217, -0.012942, -7.4671e-06, 0.00047014, 0.0),
    14: (0.1333, -0.001457, -0.034034, 0.010495, -0.0006922, 0.0),
    15: (0.0, -0.061307, 0.0072252, -0.00020812, -2.1416e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.3059, 0.25, 1.54),  # 1
    (1.2033, 2.0173, None),
    (1.722, 0.3109, 1.55),
    (2.6292, 0.3455, None),
    (-5.7791, 0.239, 1.67),  # 5
    (-11.8992, 0.1853, None),
    (0.0, -0.1663, None),
    (2.363, 0.5899, 1.55),
    (-2.7237, 0.5613, None),
    (4.6514, 0.2626, 1.67),  # 10
    (2.5571, 0.25, None),
    (5.8634, 1.1805, 1.54),
    (-1.6491, 0.3907, None),
    (-2.0075, 0.25, 1.67),
    (7.5581, 0.8333, None),  # 15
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
lens = build(ROWS, angle=69.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
