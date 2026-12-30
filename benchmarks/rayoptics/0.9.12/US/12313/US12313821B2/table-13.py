"""Camera lens, 6 elements, 11.37 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 4.94236

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00042561, -0.00091881, 0.00090985, -0.0005655, 0.00020137, -4.3178e-05, 5.3155e-06, -3.3259e-07, 6.5684e-09),
    2: (0.0, -0.028214, 0.025726, -0.016318, 0.0073164, -0.0022226, 0.00043203, -5.0657e-05, 3.2291e-06, -8.4694e-08),
    3: (0.0, 0.0024869, 0.029728, -0.025456, 0.011913, -0.0032711, 0.00048699, -2.6807e-05, -1.5804e-06, 1.9566e-07),
    4: (0.0, 0.033333, 0.022697, -0.033896, 0.031511, -0.020902, 0.009689, -0.0028429, 0.00046498, -3.1448e-05),
    5: (0.0, -0.03127, 0.041317, -0.052861, 0.046982, -0.029937, 0.013367, -0.0038668, 0.00064516, -4.7088e-05),
    6: (0.0, -0.038961, 0.052129, -0.046876, 0.019736, -0.0018805, -0.0013934, 0.0005198, -5.18e-05, -1.0588e-06),
    7: (0.0, -0.010574, 0.023692, -0.017144, -0.004776, 0.011922, -0.0067461, 0.0019083, -0.00027498, 1.5945e-05),
    8: (0.0, 0.0021706, -0.0040322, 0.0036476, -0.009873, 0.0089522, -0.0043026, 0.0011836, -0.00017687, 1.1191e-05),
    9: (0.0, 0.013319, -0.0030821, -0.0058292, 0.0029843, -0.00083447, -2.9933e-05, 9.2357e-05, -2.3873e-05, 2.0838e-06),
    10: (0.0, -0.010922, 0.022746, -0.01915, 0.0086882, -0.0026397, 0.00052278, -6.0547e-05, 3.2142e-06, -2.3989e-08),
    11: (0.0, -0.093845, 0.048261, -0.023968, 0.0088153, -0.0022599, 0.00038232, -3.9422e-05, 2.1124e-06, -3.9529e-08),
    12: (0.0, -0.077042, 0.028856, -0.010934, 0.0032147, -0.00067956, 9.7992e-05, -9.0784e-06, 4.8305e-07, -1.1134e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.69948, 1.894, 1.5444),  # 1
    (9.8163, 0.09, None),
    (-38.33633, 0.35, 1.6359),
    (6.83565, 0.691, None),
    (10.38012, 0.341, 1.67),  # 5
    (12.12128, 0.158, None),
    (30.09932, 0.677, 1.5661),
    (70.82193, 0.785, None),
    (-4.70461, 0.642, 1.661),
    (-4.63041, 0.31, None),  # 10
    (4.89784, 0.528, 1.5444),
    (3.75987, 0.3, None),
    (0.0, 0.21, 1.5168),
    (0.0, 4.125, None),  # 14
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
lens = build(ROWS, angle=23.865)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
