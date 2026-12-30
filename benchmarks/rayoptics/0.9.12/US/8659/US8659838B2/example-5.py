"""Miniature camera lens, 5 elements, 4.95 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.7128

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.0090835, -0.0053029, 0.00061939, -0.0088472, 0.00044408, 0.0018605, -0.0031735),
    2: (-50.0, 0.0064507, -0.0095468, 0.0060733, -0.0057496, -0.02912, 0.023702),
    4: (23.045, 0.029759, 0.030766, -0.039498, 0.068657, -0.05636, -0.00050575),
    5: (0.56138, 0.037403, 0.053414, -0.040337, 0.093197, -0.043382, -0.00026385),
    6: (6.0547, -0.048941, -0.023104, 0.051432, -0.0073129, -0.046935, 0.038891),
    7: (2.0329, -0.022104, -0.00028834, 0.0067031, 0.0014227, 0.00019302, -0.00036898),
    8: (-1.6798, -0.018481, 0.012303, -0.0040321, 0.00017316, 0.00025859, -6.1955e-05),
    9: (-2.7038, -0.023692, 0.012174, -0.0011857, 5.1281e-05, -2.6199e-05, 9.1959e-07),
    10: (-2.5193, -0.019368, 0.0074144, -0.00029854, -9.5134e-05, 1.1269e-05, -3.43e-07),
    11: (29367.0, -0.026235, 0.0036566, -0.00045778, 3.2109e-05, -2.2944e-06, 1.5566e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.666, 0.82, 1.5447),  # 1
    (-18.998, 0.02, None),
    (0.0, 0.07, None),
    (30.109, 0.27, 1.632),
    (2.917, 0.533, None),  # 5
    (-4.011, 0.483, 1.632),
    (-3.572, 0.45, None),
    (-4.535, 0.819, 1.5447),
    (-1.823, 0.744, None),
    (-1.697, 0.45, 1.62971),  # 10
    (519.551, 0.327, None),
    (0.0, 0.411, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
lens = build(ROWS, angle=35.453)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
