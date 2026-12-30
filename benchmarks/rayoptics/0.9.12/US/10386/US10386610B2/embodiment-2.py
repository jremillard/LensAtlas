"""Miniature camera lens, 6 elements, 4.295 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.95227

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.49334, 0.0022034, -0.0023821, -0.034886, -0.0052799, 0.0071526, 0.025247, -0.027289),
    3: (-3.8738, -0.14306, 0.11051, -0.031027, -0.035565, 0.012332, 0.012194, -0.018947),
    4: (14.251, -0.15829, 0.17983, -0.048388, -0.015755, 0.008495, 0.0025046, -0.014537),
    5: (4.7974, -0.044436, 0.081914, -0.043867, 0.013691, -0.018121, 0.051344, -0.045048),
    6: (0.0, -0.052567, -0.010403, -0.013996, -0.021783, 0.022621, -0.024814, 0.015673),
    7: (-6.571, -0.067428, -0.03182, 0.0013185, 0.0048252, -0.012931, 0.0084288, -0.0022707),
    8: (-53.218, -0.12816, 0.073251, -0.012471, -0.00015254, 0.002242, -0.0013479, 0.00021747),
    9: (-39.69, -0.12081, 0.059403, -0.0017541, -0.002168, -0.00024841, 0.00013845, -8.2073e-06),
    10: (-7.194, -0.052428, 0.0039895, -0.001942, -0.0011408, 0.00069229, -0.00016682, 9.9655e-06),
    11: (0.0, 0.041076, -0.03176, 0.0089671, -0.0015642, 0.00017655, -1.5655e-05, 9.7638e-07),
    12: (-1.3612, 0.021739, -0.015309, 0.0058783, -0.00098359, 9.0221e-05, -4.2491e-06, 4.7406e-08),
    13: (-400.0, 0.0052983, -0.0081449, 0.0026966, -0.00050774, 5.2812e-05, -2.6919e-06, 5.1697e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.835, 0.2, 1.5439),  # 1
    (0.0, 0.243, 1.5439),  # 2: stop
    (5.203, 0.047, None),
    (4.728, 0.245, 1.6448),
    (2.762, 0.425, None),  # 5
    (9.915, 0.662, 1.5439),
    (-4.563, 0.288, None),
    (-4.423, 0.298, 1.902),
    (-10.547, 0.288, None),
    (2.518, 0.578, 1.5352),  # 10
    (231.249, 0.964, None),
    (-1.442, 0.249, 1.5352),
    (-38.465, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.153, None),  # 15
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
lens = build(ROWS, angle=42.01)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
