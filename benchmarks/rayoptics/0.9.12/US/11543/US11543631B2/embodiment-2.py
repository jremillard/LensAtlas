"""Wide-angle lens, 5 elements, 1.949 mm, f/2.07. RayOptics 0.9.12.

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
EPD = 0.941546

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-20.792, 0.32986, 0.24322, -3.3218, 19.649, -68.87, 152.65, -208.85, 161.31, -54.191),
    3: (-49.804, 1.1692, -6.1779, 75.834, -707.24, 4452.3, -17995.0, 44692.0, -61990.0, 36481.0),
    5: (-13.884, -0.043954, 4.0426, -117.1, 1868.8, -18392.0, 112310.0, -414180.0, 841350.0, -719940.0),
    6: (-3.1485, 1.4549, -17.595, 120.78, -570.67, 1817.2, -3886.3, 5360.7, -4306.8, 1528.9),
    7: (11.427, 1.8026, -17.326, 102.46, -402.71, 1058.8, -1857.2, 2080.7, -1336.3, 373.14),
    8: (34.975, 0.63854, -5.798, 25.088, -69.775, 130.16, -163.53, 132.69, -62.715, 13.104),
    9: (5.7126, 0.70133, -3.113, 9.8937, -24.734, 46.976, -59.386, 45.254, -18.45, 3.0158),
    10: (-1.2059, -0.03091, 1.1816, -5.1037, 10.927, -13.849, 10.516, -4.4951, 0.94731, -0.06928),
    11: (-5.1565, 0.232, -0.87693, 1.1505, -0.96531, 0.54158, -0.19561, 0.041241, -0.0040862, 8.5695e-05),
    12: (-2.7007, -0.064641, -0.20333, 0.33324, -0.2855, 0.15571, -0.055263, 0.012294, -0.0015536, 8.5045e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.572, None),  # 1
    (2.781, 0.332, 1.6359),
    (2.239, 0.24, None),
    (0.0, 0.0, None),  # 4: stop
    (8.462, 0.75, 1.545),  # 5
    (-1.124, 0.05, None),
    (-3.03, 0.22, 1.661),
    (6.121, 0.175, None),
    (-2.73, 0.919, 1.545),
    (-0.83, 0.04, None),  # 10
    (0.727, 0.316, 1.6153),
    (0.469, 0.637, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.411, None),  # 14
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
lens = build(ROWS, angle=48.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
