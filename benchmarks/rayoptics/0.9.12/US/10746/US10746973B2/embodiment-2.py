"""Camera lens for visible and infrared light, 6 elements, 2.53 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.40556

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.554632e-05, 0.0, 0.0),
    2: (0.0, -0.001116511, 0.0, 0.0),
    3: (0.0, -0.0003281717, 7.431375e-06, 0.0),
    4: (0.0, 0.001013007, 3.5697e-05, 0.0),
    6: (0.0, -0.002319147, -2.312258e-05, 0.0),
    7: (0.0, 0.002551578, -3.432703e-06, 0.0),
    8: (0.0, 0.0005494284, -4.447697e-06, 0.0),
    9: (0.0, -0.002215066, 4.178355e-05, 0.0),
    10: (0.0, 0.002071182, -5.813936e-05, 0.0),
    11: (0.0, 0.007920742, -0.0001125644, 0.0),
    12: (0.0, -0.00286503, 6.567843e-06, -5.897881e-09),
    13: (0.0, -0.004059, -1.79e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (128.3992126, 5.031, 2.001),  # 1
    (5.496816331, 4.365, None),
    (-90.56838621, 8.0, 2.002),
    (-78.43219208, 0.367, None),
    (0.0, 0.252, None),  # 5
    (-148.6875885, 3.224, 1.497),
    (-3.981801275, 0.2, None),
    (-198.1229131, 3.515, 1.497),
    (-9.91686171, 0.2, None),
    (46.02872933, 3.038, 1.497),  # 10
    (-4.923844385, 0.2, None),
    (31.97529834, 2.266, 2.002),
    (5.688582611, 0.759, None),
    (0.0, 1.0, 1.517),
    (0.0, 0.999, None),  # 15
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
lens = build(ROWS, angle=100.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
