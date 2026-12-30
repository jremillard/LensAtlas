"""Miniature camera lens, 6 elements, 4.086 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (0.2815, 0.0, -0.00393972, 0.0, 0.00518831, 0.0, -0.0153918, 0.0, 0.00363792, 0.0, 0.00895899, 0.0, -0.0099283, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (10.0, 0.0, -0.0413208, 0.0, 0.0297435, 0.0, 0.0101914, 0.0, -0.0331381, 0.0, 0.0121655, 0.0, -0.0059624, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-10.0, 0.0, -0.0442428, 0.0, 0.0596834, 0.0, -0.0317152, 0.0, 0.0888178, 0.0, -0.141545, 0.0, 0.101735, 0.0, -0.0290403, 0.0, 0.0, 0.0, 0.0),
    6: (-20.0, 0.0, 0.0456806, 0.0, 0.112937, 0.0, -0.648173, 0.0, 1.85621, 0.0, -2.73398, 0.0, 2.05419, 0.0, -0.613763, 0.0, 0.0, 0.0, 0.0),
    7: (-10.0, 0.0, -0.0389074, 0.0, -0.0501038, 0.0, 0.0125191, 0.0, 0.0265621, 0.0, -0.111968, 0.0, 0.0788884, 0.0, -0.00566499, 0.0, 0.0, 0.0, 0.0),
    8: (10.0, 0.0, -0.0595507, 0.0, -0.0337833, 0.0, 0.0618688, 0.0, -0.138505, 0.0, 0.0711882, 0.0, 0.00970643, 0.0, -0.0100559, 0.0, 0.0, 0.0, 0.0),
    9: (-10.0, 0.0125574, -0.110912, -0.224718, 0.315434, 0.0463948, -0.148978, -0.0799582, 0.0149993, 0.0473794, 0.0109072, 0.00439912, 0.00236198, -0.0142414, -0.00851146, 0.00788757, 0.0103412, 0.00498954, -0.0103297),
    10: (-10.0, 0.0486687, -0.22981, 0.0659529, 0.0435824, 0.0177977, -0.0229959, -0.00398825, -0.0100955, 0.00262381, 0.000654043, 0.00122115, 0.00415713, 0.00145367, -0.000490237, -0.00121392, -0.000896049, -2.48164e-05, 0.000398869),
    11: (-2.921, -0.0142452, 0.0505845, -0.124648, 0.0241933, 0.0294356, 0.00359423, -0.0112878, -0.00253888, 0.00300579, -0.00230299, 0.00161899, -0.00119329, 0.00062888, 0.000266816, -5.1253e-05, -0.00015857, -1.84661e-05, 3.57206e-05),
    12: (-10.0, -0.0674932, 0.00823228, -0.00166713, -0.0264884, 0.0100344, 0.0114376, -0.00129033, -0.00243307, -0.000450935, -8.54151e-05, 0.000331411, 7.14638e-05, -5.82558e-05, -4.45364e-06, 7.78191e-07, 8.27316e-07, -8.16602e-08, 1.2193e-08),
    13: (-0.2931, -0.0756212, -0.361372, 0.159178, 0.0353172, -0.00528136, -0.0114312, 0.000475087, 0.00129255, 2.44622e-05, -0.000110886, 1.69055e-06, 5.46937e-06, -6.54776e-07, 1.16059e-08, 8.68455e-10, -1.40418e-09, -1.92416e-10, 9.35782e-11),
    14: (-4.7423, 0.00818211, -0.189708, 0.105292, 0.027091, -0.0383388, 0.00844105, 0.000207354, 0.000221843, 4.9832e-05, -0.000119202, -2.81032e-06, 1.23497e-05, -3.4621e-07, -3.76497e-07, -4.09257e-09, 6.54674e-11, 3.8465e-10, 2.1406e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.29, None),  # 1
    (0.0, -0.29, None),
    (1.7445, 0.5931, 1.543),
    (10.9151, 0.0301, None),
    (6.8447, 0.217, 1.65),  # 5
    (3.4284, 0.3764, None),
    (-28.9748, 0.4242, 1.543),
    (-7.3877, 0.1513, None),
    (-7.9, 0.3096, 1.635),
    (-100.0, 0.375, None),  # 10
    (15.9557, 0.8963, 1.534),
    (-2.4183, 0.3457, None),
    (2.9403, 0.5, 1.534),
    (1.0306, 0.6619, None),
    (0.0, 0.11, 1.514),  # 15
    (0.0, 0.21, None),  # 16
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))
