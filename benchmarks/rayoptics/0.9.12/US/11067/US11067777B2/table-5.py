"""Miniature camera lens, 7 elements, 1.58 mm, f/1.5. RayOptics 0.9.12.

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
EPD = 1.03863

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-13.6763, 0.0012501, -6.2308e-05, -1.0524e-05, 1.2716e-06, -3.565e-08),
    2: (-0.8376, -0.010663, 0.0080913, 0.00075665, -1.8033e-05, 2.1724e-05),
    3: (0.1944, -0.0037415, -0.011194, -0.0025046, -0.0031716, 0.0),
    4: (0.7958, 0.0055208, -0.01141, -0.014272, -0.00057275, 0.0),
    5: (15.3142, -0.010212, -0.023035, -0.026152, 0.0071125, 0.0),
    6: (-50.5391, 0.010128, -0.01872, -0.013517, 0.0017694, 0.0),
    8: (0.6743, -0.007569, 0.00076177, 0.0, 0.0, 0.0),
    9: (1.5449, -0.030726, 0.036967, 0.0062603, -0.0039489, 0.0),
    10: (-39.4798, -0.1337, 0.03502, -0.0083975, -0.014111, 0.0),
    11: (-11.4086, -0.072075, 0.059672, -0.017869, 0.0019601, 0.0),
    12: (-46.389, 0.00097553, 0.011269, -0.0019242, 0.00019618, 0.0),
    13: (-3.6861, -0.0012489, -0.022765, -0.0048102, 0.0018235, 0.0),
    14: (2.3846, -0.033581, -0.059279, 0.0096796, 9.7837e-05, 0.0),
    15: (0.0, -0.10381, 0.014161, -0.00090557, 0.00010405, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.284, 0.25, 1.54),  # 1
    (1.0018, 1.9759, None),
    (1.8969, 0.3309, 1.55),
    (2.9778, 0.5992, None),
    (-5.2601, 0.2503, 1.67),  # 5
    (-10.1997, 0.2799, None),
    (0.0, -0.2609, None),
    (2.1097, 0.7087, 1.55),
    (-2.8477, 0.5805, None),
    (2.8367, 0.26, 1.67),  # 10
    (1.4789, 0.0734, None),
    (2.9668, 0.9722, 1.54),
    (-1.5244, 0.3585, None),
    (-4.0843, 0.25, 1.67),
    (3.4864, 0.8714, None),  # 15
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
lens = build(ROWS, angle=63.1)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
