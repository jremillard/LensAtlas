"""Miniature camera lens, 4 elements, 0.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.12122698, -0.015391808, -0.0011310211, 1.6100552e-05, 4.7140535e-05, 1.5202382e-05, 5.1565113e-07, -7.7737084e-07, -2.8713827e-07, -7.3754543e-08, 4.0863546e-09, 7.7410874e-09, 2.4728386e-09, 9.8382699e-10, -1.0275973e-10, -1.0406251e-10, -2.573716e-11, 7.7943813e-12),
    4: (-1.0, 0.10134434, 0.019564144, -0.047888274, 0.025867013, 0.015280372, 0.0028867398, -0.0012522708, -0.0015025692, -0.00088779349, -0.00038544104, -0.00010121616, 1.4384953e-05, 3.0514916e-05, 3.4476114e-05, 2.0454756e-05, 6.8842829e-06, -2.4711604e-06, -3.4993937e-06),
    5: (-1.0, 0.021293579, -0.034967486, 0.053862522, -0.0016168842, -0.0019667203, -0.00024126701, -0.00074077964, -0.00032523553, 0.00037245701, 0.0001278292, 1.5497807e-05, -1.1465342e-05, -9.4093863e-06, -5.1098939e-06, -4.3702318e-06, -7.6964885e-06, -2.1391669e-07, 1.9374794e-06),
    6: (-1.0, -0.018992257, 0.17366132, -0.23534057, 0.052112737, 0.18552909, 0.078213362, -0.15933124, -0.30495393, -0.3100887, -0.11326771, 0.34408415, 0.96065666, 0.91216148, 1.3713761, -2.0090641, -2.3622314, -5.7354777, 7.6898338),
    8: (-1.0, -0.0060851748, -0.13860315, -0.87651608, 4.2530856, -4.4239455, -7.0551584, -0.52863607, 29.711656, 35.367037, -49.224855, -113.19545, -70.174265, 68.172788, 224.64106, 612.4142, 155.233, -2487.7269, 1581.7092),
    9: (-1.0, 0.0091393117, -0.021857621, -0.023860851, -0.019307445, 0.052533825, 0.020377416, -0.023639621, -0.033173528, -0.020551167, 0.0016091656, 0.01621675, 0.017359288, 0.010345716, -1.3171602e-05, -0.0083417454, -0.0098424635, -0.0061108055, 0.0089355225),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.8278, 1.25, 1.7725),  # 1
    (4.2125, 2.8336, None),
    (-1.9506, 1.1176, 1.53391),
    (2.6472, 0.5075, None),
    (1.5542, 2.3682, 1.6336),  # 5
    (199.9999, 0.2587, None),
    (0.0, 0.2009, None),
    (-9.091, 1.7427, 1.53391),
    (-0.9756, 1.2, None),
    (0.0, 0.7, 1.5168),  # 10
    (0.0, 0.3376, None),  # 11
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
print(json.dumps(out))
