"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (80.9185, 0.0012949, -8.357e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0871, 0.0068868, -0.0036145, -0.00029314, 0.00014622, 6.1427e-05, -2.1257e-05, 1.6719e-06),
    3: (-1.7174, 0.016856, -0.029755, 0.0070073, 0.0, 0.0, 0.0, 0.0),
    4: (-0.3195, 0.064502, -0.17936, 0.86103, -2.382, 3.9007, -3.3904, 1.245),
    6: (-99.99, 0.036364, -0.73168, 4.8747, -18.215, 38.446, -42.853, 19.603),
    7: (2.4279, -0.088074, 0.072869, -0.076347, 0.049216, -0.01439, -0.00091794, 0.0010099),
    8: (-9.4336, -0.0055379, -0.0017057, 0.00029045, -0.00059467, 0.00050862, -0.00012872, 1.0435e-05),
    9: (-39.1353, 0.012814, -0.035902, 0.024478, -0.011705, 0.0035186, -0.00055063, 3.411e-05),
    10: (-63.0516, 0.056579, -0.061381, 0.034077, -0.012954, 0.0032879, -0.00048588, 3.0345e-05),
    11: (2.776, -0.018081, 0.015869, -0.0092783, 0.0041333, -0.00099505, 0.00011455, -4.9661e-06),
    12: (-5.4714, -0.0075024, -0.0033703, 0.0017705, -0.00043553, 6.0995e-05, -4.3697e-06, 1.239e-07),
    13: (-0.2997, -0.049202, 0.0089282, -0.0015092, 0.00013816, -5.1576e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.3123, 0.8827, 1.53),  # 1
    (1.7386, 1.2142, None),
    (1.9317, 0.4799, 1.62),
    (1.5302, 0.5877, None),
    (0.0, 0.0563, None),  # 5
    (-105.6164, 1.1231, 1.53),
    (-2.6504, 0.479, None),
    (2.3526, 0.7699, 1.53),
    (5.9971, 0.4645, None),
    (-4.3889, 0.7634, 1.53),  # 10
    (-4.9108, 0.0842, None),
    (1.6651, 1.45, 1.53),
    (2.7652, 0.5906, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.8344, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
