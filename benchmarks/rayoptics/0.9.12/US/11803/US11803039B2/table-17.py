"""Wide-angle lens, 6 elements, 2.347 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 1.15049

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-30.351, 0.073023, -0.028093, 0.0098547, -0.0025012, 0.00041661, -3.8995e-05, 6.978e-07, 1.9363e-07, -1.192e-08),
    3: (0.0, 0.19127, -0.13771, 0.20628, -0.27213, 0.2665, -0.17238, 0.069535, -0.015761, 0.0015112),
    4: (-0.79791, 0.047188, -0.034172, 0.024496, 0.77836, -3.9677, 9.0851, -11.26, 7.2794, -1.9455),
    5: (-61.047, 0.015409, -0.23736, 2.243, -13.382, 49.474, -115.59, 165.08, -131.42, 44.592),
    7: (0.0, -0.049108, 0.10576, -1.529, 7.5059, -23.684, 45.965, -53.096, 31.481, -6.5593),
    8: (-0.15878, -0.098232, -0.76435, 5.3422, -22.674, 59.819, -99.99, 102.46, -58.882, 14.564),
    9: (0.0, -0.31889, 0.23329, -1.6578, 6.69, -16.353, 24.866, -22.882, 11.507, -2.3982),
    10: (-98.55, -0.03384, -0.20006, 0.39649, -0.48058, 0.43824, -0.28694, 0.12275, -0.030029, 0.0031507),
    11: (-14.522, -0.028291, 0.066033, -0.070711, 0.049097, -0.022178, 0.0068538, -0.001472, 0.00019434, -1.1245e-05),
    12: (-3.5855, -0.14759, 0.10129, -0.053109, 0.016972, 0.0050684, -0.0057361, 0.0017537, -0.00024029, 1.2772e-05),
    13: (-0.035782, -0.1126, 0.036471, -0.0097231, 0.0022072, -0.00036885, 4.1379e-05, -2.928e-06, 1.1801e-07, -2.0656e-09),
    14: (-5.1098, -0.051158, 0.016437, -0.0043666, 0.00082516, -0.00010564, 8.8705e-06, -4.6537e-07, 1.3917e-08, -1.8427e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.157, None),  # 1
    (-3.719, 0.587, 1.5444),
    (69.794, 1.044, None),
    (1.918, 0.495, 1.5444),
    (50.283, 0.031, None),  # 5
    (0.0, 0.259, None),  # 6: stop
    (-33.707, 0.468, 1.5267),
    (-4.687, 0.157, None),
    (10.558, 0.268, 1.67),
    (4.28, 0.213, None),  # 10
    (-7.604, 1.142, 1.5444),
    (-0.773, 0.05, None),
    (3.851, 0.525, 1.6153),
    (0.781, 0.738, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.353, None),  # 16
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
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
