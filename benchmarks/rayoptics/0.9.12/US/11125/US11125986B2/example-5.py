"""US11125986B2/example-5: 26-element zoom with odd aspheres at two positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d18, d27, d30, d36
    (28.5, 2.76, 40.6, 0.602, 30.789, 8.22, 21.186),
    (108.299, 2.77, 11.8, 57.177, 1.183, 1.001, 1.436),
]

ASPHERES = {  # K, then A4 to A20
    1: (0.0,
        3.5224447e-07, -2.9786159e-08, 5.5055783e-09, -5.2425191e-10, 3.4987434e-11, -1.7982906e-12, 6.927803e-14,
        -1.8152166e-15, 2.6607084e-17, -4.7729302e-20, -5.2605862e-21, 8.1671045e-23, -4.0566291e-25, 1.8336515e-30,
        5.5852243e-32, 1.7478371e-33, -2.097556e-35),
    19: (0.0,
         2.1484902e-06, 4.0787471e-08, -6.5206453e-09, -7.5116429e-11, 1.3750852e-11, 1.8361774e-11, -1.7220163e-12,
         -1.4348971e-13, 2.7533588e-14, -1.3271973e-15, 1.1281959e-17, 7.9822695e-19, -1.6732247e-20, 0.0,
         0.0, 0.0, 0.0),
    32: (0.0,
         -9.6245891e-07, 0.0, -1.438054e-09, 0.0, 2.5394744e-11, 0.0, -2.4737707e-13,
         0.0, 1.4389602e-15, 0.0, -5.167694e-18, 0.0, 1.1221112e-20, 0.0,
         -1.3506704e-23, 0.0, 6.9189754e-27),
}  # fmt: skip


def rows(d18, d27, d30, d36):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 50."""
    return [
        (185.0811, 2.5, (1.8485, 43.79)),
        (49.11741, 28.57, None),
        (-70.70626, 2.5, (1.6956, 59.05)),
        (-114.31185, 0.121, None),
        (92.0497, 4.526, (1.85896, 22.73)),
        (123.65254, 3.111, None),
        (182.66405, 9.317, (1.497, 81.54)),
        (-189.53129, 0.12, None),
        (138.83666, 2.2, (1.89286, 20.36)),
        (105.26316, 15.717, None),
        (95.23876, 11.858, (1.43875, 94.66)),
        (-366.30535, 0.12, None),
        (119.03776, 2.2, (1.84666, 23.78)),
        (55.65533, 1.259, None),
        (58.16227, 13.274, (1.43875, 94.66)),
        (-448.71196, 0.12, None),
        (87.73215, 5.635, (1.92119, 23.96)),
        (338.25789, d18, None),
        (2343.50595, 2.0, (1.90366, 31.31)),
        (35.24312, 5.495, None),
        (-141.35313, 1.01, (1.5941, 60.47)),
        (31.79797, 2.347, (1.95375, 32.32)),
        (44.79347, 1.271, None),
        (50.99786, 5.331, (1.85025, 30.05)),
        (-93.18999, 3.405, None),
        (-31.96941, 1.001, (1.6956, 59.05)),
        (-84.24043, d27, None),
        (-75.60987, 1.0, (1.95375, 32.32)),
        (86.0854, 3.018, (1.89286, 20.36)),
        (-330.73913, d30, None),
        (0.0, 1.052, None),  # 31, stop
        (242.43911, 3.903, (1.95375, 32.32)),
        (-77.73478, 0.12, None),
        (48.34305, 10.581, (1.55032, 75.5)),
        (-139.34994, 1.0, (1.883, 40.69)),
        (94.18521, d36, None),
        (74.55414, 6.291, (1.48749, 70.24)),
        (-92.69129, 0.121, None),
        (35.31488, 8.284, (1.43875, 94.66)),
        (-407.8286, 0.011, None),
        (47.62501, 1.0, (1.95375, 32.32)),
        (20.83501, 9.615, (1.53172, 48.84)),
        (75.36152, 2.979, None),
        (-424.15056, 6.338, (1.59522, 67.73)),
        (-24.58228, 1.0, (1.963, 24.11)),
        (50.85543, 12.0, None),
        (105.66464, 6.94, (1.89286, 20.36)),
        (-98.23575, 0.2, None),
        (0.0, 2.62, (1.51633, 64.14)),
        (0.0, 39.4, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 31:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius, cc=conic, coefs=[0.0, 0.0, 0.0, *terms]  # starts with r^1
            )
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{i}"] = lens["analysis_results"]["parax_data"].fod.efl
    if i == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
