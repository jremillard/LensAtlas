"""Miniature camera lens, 6 elements, 3.397 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 1.21321

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.81975, -0.068183, 0.17697, -1.2436, 2.0849, -0.45942, 0.62028, -3.1551, 0.0, 0.0),
    3: (0.0, -0.10889, 0.037325, -1.5669, 3.3346, 0.079496, 1.2094, 0.00073228, 0.0, 0.0),
    4: (0.0, -0.11193, 0.017313, -1.7978, 3.5643, 1.4867, -0.56133, 0.0016763, 0.0, 0.0),
    5: (0.0, -0.04771, -0.20955, 0.36475, -1.1472, -0.71316, 0.28682, 3.8316, 0.0, 0.0),
    6: (0.37008, -0.10969, 0.15069, -0.18467, 0.060952, -0.77552, -1.6149, -1.0726, 0.0, 0.0),
    7: (-5.0103, -0.099076, -0.0059425, 0.017691, 0.033922, -0.28413, -0.23551, 0.22125, 0.0, 0.0),
    8: (-13.647, -0.1201, 0.083428, -0.98046, 1.6872, -2.4765, 2.3313, -0.69524, 0.0, 0.0),
    9: (0.0, -0.061997, -0.46101, 0.81027, -0.61382, -0.22317, 0.51697, -0.16839, 0.0, 0.0),
    10: (0.0, 0.04971, -0.291, -0.15251, 1.1695, -1.6272, 0.91207, -0.18141, 0.0, 0.0),
    11: (-5.544, 0.20808, -0.43709, 0.43621, -0.2406, 0.074497, -0.012052, 0.00078759, 0.0, 0.0),
    12: (11.319, -0.137, -0.21679, 0.29123, -0.12141, 0.0079644, 0.009899, -0.0035345, 0.0004909, -2.5482e-05),
    13: (-2.9248, -0.25357, 0.20141, -0.13571, 0.071227, -0.025905, 0.0060328, -0.00084739, 6.4919e-05, -2.0695e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (1.505, 0.469, 1.5439),
    (8.427, 0.114, None),
    (-37.399, 0.344, 1.5439),
    (-7.313, 0.19, None),  # 5
    (-2.482, 0.338, 1.5672),
    (-1.138, 0.081, None),
    (-1.688, 0.291, 1.6713),
    (3.726, 0.13, None),
    (3.314, 0.764, 1.6713),  # 10
    (-3.21, 0.181, None),
    (10.007, 0.551, 1.5843),
    (1.398, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.38, None),  # 15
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
lens = build(ROWS, angle=43.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
