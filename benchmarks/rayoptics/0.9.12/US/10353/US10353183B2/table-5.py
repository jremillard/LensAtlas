"""Wide-angle lens, 9 elements, 6.165 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.370127, 1.699406e-05, -1.069473e-07, 1.465769e-10, -5.695906e-14),
    2: (-0.5723285, 0.0001245508, 9.426423e-07, 5.492683e-09, 1.307686e-10),
    4: (-0.4300995, -4.871245e-05, -1.984065e-07, -1.267792e-08, 1.198372e-10),
    5: (0.4644583, 0.0001893597, -5.041696e-07, -1.354202e-08, 2.365872e-10),
    6: (-6.55154, -0.0001133139, 4.541605e-06, -6.808611e-08, 1.041814e-09),
    7: (9.035099, -0.0002387423, -4.205935e-07, 2.041335e-08, 3.522812e-10),
    8: (29.15106, -0.0002386921, -6.549488e-06, 3.567825e-08, 1.07155e-09),
    9: (-0.1711866, -0.0008347412, 5.094793e-06, -9.231836e-08, -1.433059e-09),
    10: (0.8989668, 0.0001414611, -9.569978e-06, 2.012949e-07, -4.444287e-09),
    11: (50.0, 0.0006603477, 1.266918e-05, -4.607499e-07, 5.721538e-10),
    12: (-10.60362, -0.0002840374, 6.019801e-06, 5.758939e-07, -1.745097e-08),
    13: (-19.16015, -0.0008231024, -1.152206e-05, 4.484477e-07, -6.051907e-09),
    14: (-25.50824, 0.0001628115, -2.234133e-05, 1.681755e-07, 4.641e-09),
    15: (-6.658597, -0.0001756415, 1.309262e-05, 2.328071e-07, -1.041996e-10),
    16: (-12.22669, -0.001875923, -1.205117e-05, 9.303431e-07, -1.977824e-08),
    17: (-9.226652, -0.002022724, 1.561214e-05, -1.440317e-08, -3.400772e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (54.81314607, 7.995, 1.565),  # 1
    (6.284050813, 20.021, None),
    (0.0, -1.328, None),
    (12.99154508, 4.937, 1.565),
    (-14.44355481, 2.003, None),  # 5
    (23.52813799, 3.515, 1.543),
    (-32.99833585, 0.386, None),
    (-50.57829115, 1.874, 1.661),
    (6.65502044, 0.304, None),
    (9.990243724, 2.438, 1.565),  # 10
    (-1429.027789, 0.05, None),
    (12.71223434, 2.349, 1.565),
    (18.57368315, 2.245, None),
    (-5.41231417, 0.748, 1.565),
    (-4.044623666, 0.05, None),  # 15
    (3.980510886, 0.896, 1.661),
    (3.396424336, 1.0, None),
    (0.0, 0.2, 1.517),
    (0.0, 1.884, None),
    (0.0, 0.014, None),  # 20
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
