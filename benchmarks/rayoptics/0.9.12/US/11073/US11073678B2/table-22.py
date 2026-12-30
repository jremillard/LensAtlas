"""Miniature camera lens, 4 elements, 1.96 mm. RayOptics 0.9.12.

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
EPD = 0.485254

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-18.929, 0.061807, -0.019653, 0.0036433, -0.00028286, 2.2128e-06, 0.0),
    2: (-12.0008, 0.10665, -0.063678, 0.022928, -0.0045698, 0.00044866, -1.6718e-05),
    4: (20.3667, -0.25094, 0.93575, -6.1312, 19.527, -32.107, 21.523),
    5: (7.9284, -0.2544, 0.13784, -1.1005, 2.165, -1.9472, 0.65683),
    6: (-2.211, 0.12755, -0.14281, -0.022632, 0.055795, -0.018187, 0.0018761),
    7: (-4.0445, 0.20651, 0.18327, -0.51541, 0.36546, -0.11068, 0.012465),
    8: (-6.2138, -0.0093809, -0.20258, 0.035539, 0.044755, -0.017298, 0.0015072),
    9: (-2.9989, -0.13484, -0.034918, 0.05476, -0.022877, 0.0044359, -0.00033669),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.838, 0.5179, 1.65),  # 1
    (-3.2641, 0.7462, None),
    (0.0, 0.2208, None),
    (-33.6367, 0.7763, 1.55),
    (-7.4822, 0.2016, None),  # 5
    (2.929, 0.8642, 1.55),
    (-1.2434, 0.05, None),
    (0.9968, 0.35, 1.67),
    (0.5499, 0.413, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.55, None),  # 11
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
lens = build(ROWS, angle=50.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
