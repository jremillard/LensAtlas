"""Camera lens, 6 elements, 10.654 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (1.1252394, -0.0011195845, 0.0018411581, -0.00092037594, -0.00095871814, 0.0013308295, -0.00063927134, 0.00014132573, -1.2238915e-05),
    4: (-10.9956411, -0.0018781744, 0.0044187676, -0.0014866119, -0.001027532, 0.0014165232, -0.00063430044, 0.00013029139, -1.0617571e-05),
    6: (1.4496508, -0.0017152531, -0.00031469481, -0.00013221171, -0.00061295268, -0.00025422754, 0.00060987875, -0.00028657696, 4.3797617e-05),
    7: (-3.8613231, -0.0012484184, -0.00029012815, -0.00064327112, -0.00027881716, 0.00025682385, 2.6031538e-05, -4.5344653e-05, 8.2265111e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.8215, 1.7, 1.48749),  # 1
    (5.6874, 1.99, None),
    (5.9766, 2.62, 1.88441),
    (72.0497, 0.1, None),
    (0.0, 1.66, None),  # 5
    (-7.7649, 0.75, 2.154),
    (10.4288, 1.05, None),
    (82.1513, 2.44, 1.788),
    (-6.1533, 0.2, None),
    (11.1776, 2.53, 1.883),  # 10
    (-21.5066, 1.27, None),
    (-7.4004, 0.99, 1.54814),
    (33.2633, 3.7, None),  # 13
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
