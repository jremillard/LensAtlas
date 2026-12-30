"""Miniature camera lens, 4 elements, 2.1 mm. RayOptics 0.9.12.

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
EPD = 0.51936

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.9209, 0.059287, -0.020174, 0.0042727, -0.00052417, 2.8305e-05, 0.0),
    2: (-18.3707, 0.061108, -0.036796, 0.013571, -0.0030424, 0.00037325, -1.8737e-05),
    4: (20.3667, -0.14881, 0.0056854, 0.093982, -0.98729, 1.7037, -0.89382),
    5: (7.9284, -0.081807, -0.12782, -0.14113, 0.37543, -0.39943, 0.14407),
    6: (0.0, 0.23366, -0.36276, 0.35094, -0.21112, 0.064604, -0.0075356),
    7: (-4.3338, -0.030842, 0.038916, 0.013186, 0.0044082, -0.01047, 0.0023714),
    8: (-1.3881, -0.42997, 0.24761, -0.15669, 0.076219, -0.018869, 0.0017697),
    9: (-3.0108, -0.18845, 0.096846, -0.037668, 0.0091271, -0.0011786, 6.0656e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.3355, 0.4971, 1.67),  # 1
    (-3.7769, 0.715, None),
    (0.0, 0.2978, None),
    (21.3506, 0.6838, 1.55),
    (-18.3953, 0.2462, None),  # 5
    (32.29, 0.8165, 1.55),
    (-0.7676, 0.05, None),
    (1.0699, 0.35, 1.67),
    (0.4848, 0.4836, None),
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
lens = build(ROWS, angle=49.75)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
