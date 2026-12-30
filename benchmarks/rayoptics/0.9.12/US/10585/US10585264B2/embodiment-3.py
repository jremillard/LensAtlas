"""Miniature camera lens, 6 elements, 3.717 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.065

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.6296, -0.027620135, -0.011957216, -0.001987303, -0.020651503, 0.029052934, -0.017417944, 0.002786999),
    3: (25.935, -0.19458243, 0.066257207, -0.03092062, 0.007795164, -0.004207086, -0.003667191, -0.000512928),
    4: (17.203, -0.19089987, 0.029222617, 0.01175206, -0.023555804, 0.010108492, -0.01116746, 0.000924191),
    5: (-90.732, -0.092754989, -0.1668011, 0.16924432, -0.051251925, 0.002971418, -0.00096521, 0.000429693),
    6: (7.5289, -0.05618034, -0.17146437, 0.13564289, 0.002941458, -0.009630202, -0.003190242, 0.00115467),
    7: (-2.5501, -0.023275951, -0.080577852, 0.087654214, -0.016766202, 0.002706728, -0.002107818, 0.000379195),
    8: (-0.24586, -0.014549747, 0.062318298, 0.029518368, -0.013081049, -0.005301662, 0.002290247, -0.000105239),
    9: (-8.1704, -0.085518031, 0.076856874, -0.017685797, -0.001344717, 0.000748762, -0.000217988, 1.11e-05),
    10: (7.5771, -0.046583585, 0.02457282, -0.023008503, 0.006374929, -0.001063895, -1.92e-05, 5.67e-05),
    11: (-0.37831, 0.11592456, -0.034993261, 0.003478448, 0.000396321, -0.000138113, 0.000108078, 2.43e-05),
    12: (0.17716, 0.028619916, -0.052462016, 0.024841129, -0.007271248, 0.000916006, 0.000146904, -3.81e-05),
    13: (-0.6875, -0.048159771, 0.006637598, -0.000421513, -4.31e-05, 1.14e-05, -8.1e-07, 1.25e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.021, None),  # 1
    (4.93, 0.438, 1.7049),
    (6.186, 0.054, None),
    (5.125, 0.827, 1.6523),
    (-7.921, 0.051, None),  # 5
    (-5.54, 0.237, 1.6052),
    (-2.428, 0.164, None),
    (-1.621, 0.244, 1.615),
    (-7.624, 0.177, None),
    (5.029, 0.535, 1.544),  # 10
    (-1.91, 1.013, None),
    (-3.045, 0.353, 1.7167),
    (3.501409, 0.448, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.3152018, None),  # 15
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
lens = build(ROWS, angle=43.375)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
