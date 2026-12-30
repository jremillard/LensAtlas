"""Wide-angle lens, 6 elements, 3.829 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.298197, 0.00739343, 0.00506119, 0.000171347, -0.000225134, 0.0, 0.0),
    3: (50.0, -0.0176294, -0.00444747, 0.00154839, -0.00626205, 0.0, 0.0),
    4: (12.871806, -0.0448912, -0.0004348, 0.00737143, -0.0174412, 0.0, 0.0),
    5: (20.979634, -0.0800832, 0.00865855, -0.0017039, -0.0077247, 0.0, 0.0),
    6: (-31.77981, -0.105376, 0.00603692, -0.0118431, -0.00580567, 0.0, 0.0),
    7: (-34.010909, -0.0356502, 0.00964506, -0.00424801, 0.000164787, 0.0, 0.0),
    8: (-50.0, -0.0273951, 0.000753633, 0.00112112, -0.000861837, 0.0, 0.0),
    9: (3.519367, -0.0227306, -0.001401, -0.00225616, 0.000718839, 0.0, 0.0),
    10: (-4.814215, -0.0247543, 0.00286671, 0.000141872, 0.000274726, 0.000108529, -3.58395e-05),
    11: (-2.187072, -0.0301374, 0.000369068, -0.000305762, -4.5142e-05, 2.49954e-05, 1.51466e-05),
    12: (-22.179587, -0.0202526, -0.00118643, -0.000198851, 4.69571e-05, 9.61642e-06, -2.53001e-06),
    13: (-4.527632, -0.0205844, 0.00244948, -0.000249597, 4.82476e-06, 7.54817e-07, -4.81098e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.19934, None),  # 1
    (2.48458, 0.347651, 1.565),
    (8.36077, 0.293601, None),
    (-4.94937, 0.23, 1.583),
    (-5.79969, 0.211262, None),  # 5
    (10.20297, 0.23, 1.65),
    (3.5127, 0.0725, None),
    (4.0967, 0.458574, 1.565),
    (-18.0776, 0.498936, None),
    (-2.4555, 1.189357, 1.565),  # 10
    (-1.16557, 0.130122, None),
    (2.80371, 0.76562, 1.583),
    (1.03137, 1.0, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.36424, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
