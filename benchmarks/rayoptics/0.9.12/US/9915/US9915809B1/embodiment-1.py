"""Miniature camera lens, 5 elements, 3.852 mm, f/2.082. RayOptics 0.9.12.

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
EPD = 1.85014

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.66293, 0.033903, 0.012522, 0.01573, -0.044853, -0.0023437, 0.058639, -0.085119),
    3: (55.824, -0.16738, 0.22277, -0.17236, -0.049006, -0.031577, -0.0057653, 0.053998),
    4: (222.65, -0.04553, 0.31551, -0.26168, 0.081013, 0.056053, -0.23455, 0.24544),
    5: (33.32, 0.059417, 0.23744, -0.23693, -0.0028761, 0.24066, 0.54944, -0.72845),
    6: (2218.7, -0.24729, -0.038346, 0.15786, -0.71382, 0.29645, 1.6937, -1.7377),
    7: (-99.036, -0.19199, -0.015861, 0.02836, -0.081837, -0.045798, 0.33119, -0.19797),
    8: (2.7812, 0.00015501, -0.008644, 0.02709, -0.044997, 0.026509, -0.0031012, -0.00098139),
    9: (-3.4314, -0.056609, 0.022957, 0.021039, -0.014481, 0.0023835, 0.000419, -0.00013913),
    10: (-26.734, -0.11784, 0.048176, -0.0087605, 0.00076445, -2.5497e-06, -3.4883e-06, -1.3589e-08),
    11: (-10.966, -0.074109, 0.026353, -0.0070089, 0.00095824, -2.9656e-05, -8.5861e-06, 7.8918e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.339, 0.267, 1.5441),  # 1
    (0.0, 0.349, 1.5441),  # 2: stop
    (7.497, 0.043, None),
    (-20.263, 0.224, 1.651),
    (6.025, 0.339, None),  # 5
    (-38.494, 0.193, 1.689),
    (397.495, 0.439, None),
    (-4.509, 0.721, 1.5441),
    (-1.051, 0.318, None),
    (-3.742, 0.396, 1.5352),  # 10
    (1.507, 0.341, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.594, None),  # 13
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
lens = build(ROWS, angle=39.985)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
