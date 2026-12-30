"""Wide-angle lens, 5 elements, 1.908 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.859459

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.2774, 0.63247, -1.0216, 1.711, -2.2527, 2.1286, -1.3606, 0.55239, -0.1283, 0.012981),
    3: (1.843, 0.8882, -2.1726, 10.743, -42.422, 116.33, -207.9, 232.1, -146.65, 39.613),
    5: (-30.203, 0.1155, 4.0456, -77.04, 754.95, -4583.5, 17541.0, -41223.0, 54326.0, -30747.0),
    6: (4.4098, -0.25242, 1.1083, -9.0779, 50.22, -181.34, 421.25, -614.96, 513.82, -187.15),
    7: (-94.204, -0.23258, -1.9707, 15.098, -65.209, 174.21, -283.44, 263.21, -120.67, 18.146),
    8: (-5.5668, -0.11906, -1.4224, 9.1695, -32.177, 71.783, -101.67, 88.137, -42.569, 8.7725),
    9: (-99.765, 0.19578, -0.80875, 2.3507, -4.4961, 5.5126, -4.288, 2.0538, -0.55487, 0.064924),
    10: (-2.0913, 0.19628, -0.54414, 0.86831, -0.76174, 0.38799, -0.15457, 0.07337, -0.027011, 0.0040832),
    11: (-3.5261, -0.27184, -0.043735, 0.40069, -0.54834, 0.40929, -0.19593, 0.059529, -0.010175, 0.00073074),
    12: (-3.9544, -0.22976, 0.20766, -0.13598, 0.060181, -0.017894, 0.0034401, -0.00039604, 2.3145e-05, -4.2551e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.149, None),  # 1
    (-3.386, 0.3, 1.5444),
    (5.466, 0.849, None),
    (0.0, -0.044, None),  # 4: stop
    (2.279, 0.727, 1.5444),  # 5
    (-2.096, 0.194, None),
    (4.811, 0.223, 1.67),
    (2.509, 0.266, None),
    (-45.465, 0.965, 1.5346),
    (-0.915, 0.072, None),  # 10
    (2.009, 0.477, 1.661),
    (0.748, 0.651, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.284, None),  # 14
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
lens = build(ROWS, angle=61.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
