"""Wide-angle lens, 6 elements, 6.1 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.99985

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.3306, 0.0021603, -9.6961e-05, 3.6282e-06, -9.2922e-08, 1.5074e-09, -1.3902e-11, 5.5861e-14, 0.0, 0.0),
    2: (-0.5525, -0.0041259, 0.00055428, -4.831e-05, 6.6893e-07, 2.5193e-07, -1.984e-08, 4.101e-10, 0.0, 0.0),
    3: (-5.5409, 0.0052521, -0.00094865, 0.00015546, -2.8446e-05, 2.6212e-06, -1.1233e-07, 1.839e-09, 0.0, 0.0),
    4: (-0.5266, 0.0029939, -0.0001494, 0.00024364, -0.00015008, 2.6038e-05, -1.862e-06, 4.8401e-08, 0.0, 0.0),
    5: (-1.0933, 0.0026235, 0.00018505, 2.6442e-06, -1.9019e-05, 3.054e-06, -1.2551e-07, -1.501e-09, 0.0, 0.0),
    6: (-99.0, 0.01186, -0.0049241, 0.0073621, -0.0059519, 0.002714, -0.00064773, 6.2924e-05, 0.0, 0.0),
    8: (-13.3231, 0.016592, -0.0038401, 0.003662, -0.0022321, 0.00076254, -0.0001374, 1.0077e-05, 0.0, 0.0),
    9: (0.0767, 0.0029287, -0.0022594, -8.1135e-06, 0.00011774, -3.5878e-05, 5.2722e-06, -2.906e-07, 0.0, 0.0),
    10: (3.1549, 0.0053099, -0.0034706, 0.0007044, -5.5807e-05, -2.4699e-05, 6.6855e-06, -4.5616e-07, 0.0, 0.0),
    11: (86.0171, -0.0059106, 8.8823e-05, 0.0003839, -8.5635e-05, -1.1464e-08, 2.9357e-06, -4.9957e-07, 3.4708e-08, -8.9109e-10),
    12: (-14.6601, -0.0012967, -0.00023624, 9.5198e-05, -1.2861e-05, 9.7993e-07, -4.6065e-08, 1.3256e-09, -2.1439e-11, 1.4901e-13),
    13: (7.688, 0.0005172, -0.00035992, 3.8966e-05, -2.1353e-06, 5.5908e-08, -7.2564e-12, -4.1362e-11, 1.0519e-12, -9.0496e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.2011, 1.7861, 1.55),  # 1
    (3.5027, 1.4946, None),
    (3.9457, 1.849, 1.55),
    (4.0036, 0.8067, None),
    (6.8963, 4.0138, 1.83),  # 5
    (-794.9462, 0.1426, None),
    (0.0, 0.2, None),
    (14.4675, 3.354, 1.55),
    (-4.7302, 0.5217, None),
    (-5.0462, 0.2, 1.68),  # 10
    (-28.481, 0.9295, None),
    (6.0756, 2.3011, 1.55),
    (42.6878, 3.9982, None),
    (0.0, 0.3, 1.51),
    (0.0, 2.0746, None),  # 15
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
lens = build(ROWS, angle=55.93)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
