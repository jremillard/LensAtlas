"""Wide-angle lens, 5 elements, 0.833 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.042  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-1.0375, 0.18323, -0.21284, 0.39976, -0.58386, 0.4278, -0.17345, 0.040246, -0.0050341, 0.00026406),
    5: (-1.5894, 0.85413, -0.63563, 0.85919, -2.8701, 4.1012, -2.9438, 1.1485, -0.23268, 0.019071),
    6: (-10.552, 0.056484, -0.062694, 0.18574, -0.28794, 0.22561, -0.074119, -0.0053055, 0.0092509, -0.0016162),
    7: (-4.4364, -0.011058, -0.0098479, 0.078703, -0.20424, 0.28362, -0.22565, 0.1044, -0.026502, 0.0028836),
    8: (-21.986, 0.31783, 0.055479, -5.1333, 36.893, -173.97, 560.12, -1172.9, 1427.1, -756.66),
    9: (-0.2199, 1.2657, -1.2733, -3.353, 21.133, -98.371, 308.65, -566.54, 548.91, -219.26),
    10: (-0.2199, 1.2657, -1.2733, -3.353, 21.133, -98.371, 308.65, -566.54, 548.91, -219.26),
    11: (-0.9295, 0.06286, -0.60132, 4.6371, -20.955, 59.948, -110.64, 129.51, -87.926, 26.656),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.944, None),  # 1
    (8.014, 0.6, 1.9108),
    (2.072, 0.683, None),
    (1.08, 0.571, 1.5444),
    (0.627, 1.473, None),  # 5
    (-4.838, 0.755, 1.6613),
    (-1.577, 0.803, None),
    (2.893, 0.4, 1.6613),
    (1.188, 0.0, None),
    (1.188, 1.041, 1.5444),  # 10
    (-1.359, 1.324, None),
    (0.0, 0.21, 1.5233),
    (0.0, 0.141, None),  # 13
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
