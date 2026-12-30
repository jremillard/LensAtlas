"""Wide-angle lens, 6 elements, 3.251 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.35458

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-21.172, 0.11153, -0.058722, 0.033985, -0.015362, 0.0049564, -0.0010515, 0.00013375, -8.9013e-06, 2.1951e-07),
    3: (-66.257, 0.15084, -0.066538, 0.038264, -0.0017291, -0.018239, 0.01657, -0.0068856, 0.0013931, -0.00011173),
    4: (-0.62105, 0.016964, -0.14262, 0.62848, -1.9729, 3.6739, -4.2265, 2.9015, -1.0748, 0.16418),
    5: (-42.836, 0.011588, -0.11397, 0.56465, -2.4623, 6.2754, -9.7374, 9.0147, -4.5142, 0.93359),
    7: (-80.0, -0.033293, -0.063635, -0.072675, 0.55863, -2.299, 4.8036, -5.5953, 3.1229, -0.53718),
    8: (-2.2683, 0.058998, -0.52771, 1.5435, -4.2246, 8.3826, -11.094, 9.1637, -4.2754, 0.85621),
    9: (-29.671, -0.15909, 0.1593, -0.51604, 1.0695, -1.531, 1.4927, -0.9247, 0.32302, -0.048161),
    10: (-26.713, -0.011811, -0.020167, 0.010959, -0.00060687, 0.00085886, -0.0019329, 0.0010657, -0.00024596, 2.0892e-05),
    11: (-3.9624, -0.040134, 0.037083, -0.051562, 0.072059, -0.057455, 0.025647, -0.006423, 0.00084575, -4.5667e-05),
    12: (-1.455, 0.11119, -0.16305, 0.14104, -0.087063, 0.037061, -0.010305, 0.0017805, -0.00017395, 7.3604e-06),
    13: (-6.2389, -0.058613, 0.0089785, 0.00096903, -0.00072204, 0.00015837, -1.913e-05, 1.3458e-06, -5.1681e-08, 8.3924e-10),
    14: (-4.457, -0.036611, 0.0099315, -0.0019938, 0.0002803, -2.679e-05, 1.6486e-06, -6.1261e-08, 1.2407e-09, -1.0474e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.875, None),  # 1
    (-5.647, 0.359, 1.5346),
    (-30.655, 1.021, None),
    (2.849, 0.334, 1.5444),
    (7.182, 0.161, None),  # 5
    (0.0, 0.114, None),  # 6: stop
    (-61.41, 0.762, 1.5444),
    (-1.396, 0.02, None),
    (17.841, 0.255, 1.64),
    (2.233, 0.539, None),  # 10
    (-4.025, 1.552, 1.5444),
    (-1.016, 0.284, None),
    (7.607, 0.569, 1.5876),
    (1.026, 0.607, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.577, None),  # 16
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
lens = build(ROWS, angle=61.19)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
