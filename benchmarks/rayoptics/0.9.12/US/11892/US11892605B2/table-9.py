"""Camera lens, 6 elements, 11.6 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.20179

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-5.9344, -0.0031352, -0.00045357, -8.4971e-05, 2.9214e-05, -1.6505e-06, -1.28e-06, 3.3265e-07, -3.2807e-08, 1.201e-09),
    3: (-1.9403, 0.0042687, 0.00035287, -0.00059908, 0.00019188, -4.0253e-05, 5.6241e-06, -4.9339e-07, 2.4078e-08, -4.8773e-10),
    4: (-99.0, -0.0072129, -0.0035201, 0.0028003, -0.0011862, 0.00029998, -4.4813e-05, 3.8424e-06, -1.705e-07, 2.8497e-09),
    5: (-19.725, -0.0075772, -0.0019624, 0.0012612, -0.00040339, 9.1719e-05, -1.3515e-05, 1.1821e-06, -5.5099e-08, 1.0818e-09),
    6: (-1.3091, 0.036851, -0.0092486, 0.0021527, -0.00026708, 1.855e-05, -4.3274e-06, 1.1868e-06, -1.4133e-07, 6.1522e-09),
    7: (99.0, 0.016275, -0.0053941, 0.0017004, -0.00042331, 7.7239e-05, -8.6607e-06, 4.0763e-07, 0.0, 0.0),
    8: (99.0, -0.01767, 0.011451, -0.0033323, 0.00061135, -6.4473e-05, 3.0928e-06, -2.4798e-08, 0.0, 0.0),
    9: (-15.287, -0.020348, 0.012031, -0.0034794, 0.00069581, -9.3342e-05, 7.4144e-06, -2.5192e-07, 0.0, 0.0),
    11: (3.6999, -0.0098456, 0.0024054, -0.00046384, 7.6136e-05, -9.2375e-06, 7.2515e-07, -3.2363e-08, 2.5296e-10, -2.8164e-21),
    12: (9.1187, 0.0018761, 5.3112e-06, 0.00019787, -4.9621e-05, 8.8157e-06, -7.99e-07, 2.6721e-08, 0.0, 0.0),
    13: (5.5064, -0.004404, 0.00018296, -1.2216e-05, 9.0748e-07, -4.1157e-08, 1.193e-09, -1.5905e-11, 0.0, 0.0),
    14: (-8.8, -0.0024424, 0.000161, -1.0754e-05, 5.6414e-07, -2.1487e-08, 5.5715e-10, -9.2535e-12, 8.8975e-14, -3.7642e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.882, None),  # 1
    (8.706, 0.888, 1.5444),
    (-6.089, 0.03, None),
    (10.203, 0.355, 1.64),
    (6.003, 0.191, None),  # 5
    (-6.317, 0.453, 1.5444),
    (170.295, 0.281, None),
    (156.183, 0.32, 1.64),
    (18.706, 0.364, None),
    (0.0, 0.192, None),  # 10: stop
    (6.605, 0.95, 1.5444),
    (-19.303, 5.778, None),
    (-17.372, 2.304, 1.5444),
    (9.034, 1.193, None),  # 14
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
lens = build(ROWS, angle=32.66)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
