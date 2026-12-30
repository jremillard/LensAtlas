"""Wide-angle lens, 4 elements, 1.43 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.65

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-99.0, 0.36795, -0.22904, -0.26071, 1.6155, -3.4295, 4.2642, -3.1714, 1.3026, -0.22639),
    3: (14.598, 0.77136, -2.3005, 26.594, -231.52, 1241.3, -4020.1, 7715.7, -8036.3, 3466.5),
    5: (-99.0, -0.21387, -5.1409, 177.4, -3835.6, 49176.0, -386010.0, 1809000.0, -4653100.0, 5081700.0),
    6: (90.249, -1.3076, 1.452, 17.69, -246.99, 1413.8, -4642.0, 9003.9, -9588.9, 4314.6),
    7: (-7.5744, -0.50815, 3.4283, -18.444, 61.569, -135.16, 177.21, -114.49, 8.4702, 19.585),
    8: (-2.4032, 2.503, -17.806, 81.379, -241.4, 464.7, -579.7, 452.74, -201.21, 38.834),
    9: (8.9129, 0.57145, -6.5203, 25.767, -63.384, 95.862, -89.502, 50.789, -16.214, 2.2567),
    10: (-5.7097, -0.18057, 0.043057, -0.05031, 0.011516, 0.08434, -0.097236, 0.046025, -0.010268, 0.00088857),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.923, None),  # 1
    (-15.285, 0.454, 1.5444),
    (3.06, 0.469, None),
    (0.0, 0.047, None),  # 4: stop
    (14.414, 0.681, 1.5444),  # 5
    (15.938, 0.068, None),
    (1.231, 0.923, 1.5444),
    (-0.487, 0.03, None),
    (4.078, 0.283, 1.67),
    (0.51, 0.3, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.563, None),  # 12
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
lens = build(ROWS, angle=57.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
