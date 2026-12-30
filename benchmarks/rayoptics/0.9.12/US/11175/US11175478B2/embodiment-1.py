"""Miniature camera lens, 4 elements, 2.84 mm, f/1.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-4.1127, 0.024716, 0.14688, -0.4034, 0.65619, -0.65254, 0.35834, -0.084156),
    2: (-11.8588, -0.20396, 0.4458, -0.69799, 0.63247, -0.29404, 0.051644, -0.0013137),
    3: (-2.5649, -0.23513, 1.1028, -2.5894, 2.9545, -1.8175, 0.60456, -0.088824),
    4: (-3.1628, 0.36434, -0.51474, 0.40162, -0.71192, 1.0568, -0.69864, 0.17158),
    5: (-99.0, -0.42141, 1.6411, -3.844, 5.1901, -4.1578, 1.8028, -0.32695),
    6: (-23.0135, -0.91307, 2.3379, -4.3716, 5.0748, -3.5032, 1.3, -0.1967),
    7: (-5.7441, 0.0065101, -0.19361, 0.050134, 0.049351, -0.031481, 0.0067772, -0.00051855),
    8: (-4.6515, 0.056084, -0.2283, 0.16651, -0.071228, 0.019163, -0.0029536, 0.00019437),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8202, 0.5027, 1.62),  # 1
    (1.258, 0.0652, None),
    (0.7703, 0.3, 1.53),
    (1.4097, 0.7377, None),
    (4.5553, 0.3854, 1.53),  # 5
    (1.1328, 0.203, None),
    (0.6865, 0.783, 1.53),
    (1.6207, 0.4289, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3749, None),  # 10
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
print(json.dumps(out))
