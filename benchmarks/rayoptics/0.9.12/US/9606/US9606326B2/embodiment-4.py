"""Wide-angle lens, 6 elements, 3.226 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (2.578127, -0.0376949, -0.0167174, -0.0278799, -0.0250835, 0.0, 0.0),
    3: (7.020191, -0.0475665, -0.0520253, 0.0133716, -0.066392, 0.0, 0.0),
    4: (50.0, -0.0733704, -0.0976, 0.0697754, -0.0772699, 0.0, 0.0),
    5: (-25.742284, -0.0676791, 0.00924872, -0.0197034, 0.00509636, 0.0, 0.0),
    6: (-47.120764, -0.0290355, 0.0227382, -0.00666589, 0.000755826, 0.0, 0.0),
    7: (-24.90664, -0.0295349, -0.0119767, -0.00237353, -0.000441275, 0.0, 0.0),
    8: (-50.0, 0.0138112, -0.0138431, -0.012152, 0.00115221, 0.0, 0.0),
    9: (-2.122558, 0.0361266, -0.0317102, 0.00313942, 0.000141402, 0.0, 0.0),
    10: (-0.481508, 0.0149566, 0.00828136, -0.00780129, 0.00245859, 0.00066035, -0.000428428),
    11: (-0.490325, -0.0121327, 0.0108669, 0.00150118, -0.000991356, -0.000115712, 5.46719e-05),
    12: (-17.26998, -0.0559544, 0.00834136, -0.00164227, -0.000442214, 0.00025079, -2.73237e-05),
    13: (-3.348543, -0.0419252, 0.00809734, -0.000976755, 4.21678e-05, 2.02274e-06, -1.93157e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0506, None),  # 1
    (2.7629, 0.3452, 1.565),
    (10.3213, 0.4103, None),
    (18.128, 0.23, 1.65),
    (4.7764, 0.05, None),  # 5
    (4.2339, 0.6831, 1.565),
    (11.9135, 0.2425, None),
    (-9.2544, 1.0859, 1.565),
    (-0.912, 0.05, None),
    (-1.5115, 0.372, 1.65),  # 10
    (-1.7194, 0.05, None),
    (1.5141, 0.392, 1.583),
    (0.6274, 1.0, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.1819, None),  # 15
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
