"""Miniature camera lens, 6 elements, 4.346 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.97545

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.57847, 0.0026987, -0.013069, -0.019883, 0.0044578, -0.0022494, 0.011772, -0.010663),
    3: (18.669, -0.13929, 0.10567, -0.020397, -0.029161, -0.00058764, -0.0053184, 0.00551),
    4: (24.41, -0.13976, 0.19283, -0.059669, -0.03379, 0.0040706, 0.011422, -0.0089489),
    5: (5.2438, -0.037091, 0.078438, -0.032484, 0.013589, -0.032949, 0.041205, -0.026991),
    6: (0.0, -0.063687, -0.025134, -0.015709, -0.017731, 0.025837, -0.02425, 0.017167),
    7: (0.61898, -0.067853, -0.028429, -0.0032868, 0.004353, -0.010856, 0.0098162, -0.0031482),
    8: (-39.136, -0.12562, 0.077047, -0.010289, -0.00042168, 0.0016017, -0.001613, 0.00028062),
    9: (-41.98, -0.11642, 0.060733, -0.0011305, -0.0022065, -0.00036561, 0.0001038, 6.0181e-06),
    10: (-1.6941, -0.05483, 0.0024479, -0.00043614, -0.00092087, 0.00060126, -0.00019266, 2.0535e-05),
    11: (-75.005, 0.046333, -0.032254, 0.0088596, -0.0015689, 0.00017763, -1.5575e-05, 9.09e-07),
    12: (-1.6423, 0.021951, -0.01567, 0.0058252, -0.00098881, 8.9848e-05, -4.2257e-06, 7.6128e-08),
    13: (-46.681, 0.0056219, -0.0082229, 0.0026625, -0.00051113, 5.2673e-05, -2.6746e-06, 5.6282e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.072, 0.15, 1.713),  # 1
    (0.0, 0.367, 1.713),  # 2: stop
    (7.919, 0.051, None),
    (5.715, 0.262, 1.902),
    (2.977, 0.406, None),  # 5
    (50.769, 0.526, 1.5439),
    (-4.527, 0.235, None),
    (-4.232, 0.415, 1.6355),
    (-12.716, 0.385, None),
    (2.717, 0.562, 1.5352),  # 10
    (-30.644, 0.892, None),
    (-1.383, 0.25, 1.5352),
    (-13.048, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 15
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
lens = build(ROWS, angle=41.665)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
