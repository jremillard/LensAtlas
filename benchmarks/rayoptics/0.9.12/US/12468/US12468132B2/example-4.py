"""Zoom lens, 19 elements, 28.81 to 194.36 mm, f/3.49 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d30, d35
    1: (0.9961, 19.5855, 9.4304, 2.2849, 17.3401),
    2: (18.1647, 6.7824, 2.335, 3.2393, 46.4248),
    3: (54.2307, 1.6671, 0.9915, 0.9975, 65.0606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 9.2029669e-06, 9.7282928e-08, -1.2940229e-09, 1.3634021e-11, -6.959936e-14, 1.3176501e-16, 9.5440166e-20),
    7: (0.0, 4.8473432e-06, 9.0764089e-08, 6.1781382e-10, -3.9966969e-11, 7.1964354e-13, -5.5017541e-15, 1.5831148e-17),
    15: (0.0, 5.5131401e-06, 2.0768593e-08, -3.1110859e-10, 1.3619354e-12, 3.6679622e-15, -5.0782568e-17, 1.5354112e-19),
    16: (0.0, 6.5202376e-06, -1.3672107e-09, 1.8313518e-10, -4.9102808e-12, 4.8113603e-14, -2.1652307e-16, 4.1016274e-19),
    27: (0.0, -5.581832e-05, 9.0022274e-08, -9.1436181e-10, 1.2071908e-11, -3.9955451e-14, 0.0, 0.0),
    28: (0.0, -2.3551824e-05, 8.7742289e-08, -7.5067163e-10, 1.0179525e-11, -3.2395123e-14, 0.0, 0.0),
    29: (0.0, 4.350497e-06, -3.4779428e-08, 3.2460015e-11, 2.5306137e-13, -1.5025806e-15, 9.5339743e-18, -1.6280576e-20),
    30: (0.0, -6.3973755e-06, -8.1191081e-09, 1.8673881e-10, -1.0958144e-12, 2.2170398e-15, 2.9230242e-19, 1.1684252e-20),
}  # fmt: skip


def rows(d5, d13, d23, d30, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (76.8011, 1.3135, 1.85478),  # 1
        (54.0634, 3.9199, 1.497),
        (173.981, 0.1, None),
        (78.4547, 3.3337, 1.67599),
        (512.2216, d5, None),  # 5
        (66.7802, 0.6249, 1.95375),
        (21.3969, 5.6912, None),
        (-34.8672, 0.9109, 1.7479),
        (31.5092, 0.0999, None),
        (31.0062, 5.2412, 1.84666),  # 10
        (-53.1642, 2.1059, None),
        (-19.2919, 0.8701, 1.69691),
        (-39.3029, d13, None),
        (0.0, 1.5002, None),
        (40.0266, 3.9563, 1.61239),  # 15
        (-139.8115, 0.248, None),
        (35.7093, 3.2235, 1.497),
        (117.613, 0.7828, None),
        (27.2537, 0.8344, 1.89214),
        (16.8772, 6.8805, 1.497),  # 20
        (-259.8917, 1.3002, None),
        (-47.5312, 0.8474, 1.74492),
        (92.4817, d23, None),
        (51.9548, 3.8604, 1.497),
        (-55.4556, 0.8433, 1.9384),  # 25
        (906.5318, 2.2491, None),
        (-69.104, 1.2628, 1.84258),
        (-50.3927, 0.1002, None),
        (74.1626, 6.4522, 1.66308),
        (-28.0967, d30, None),  # 30
        (45.3043, 3.0828, 1.91478),
        (-632.4399, 0.8369, 1.94097),
        (22.9727, 13.4509, None),
        (-44.4821, 2.5002, 1.70937),
        (-220.7101, d35, None),  # 35
    ]


def build(table, distance=1e10):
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
