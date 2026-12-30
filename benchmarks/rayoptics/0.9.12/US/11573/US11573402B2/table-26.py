"""Miniature camera lens, 6 elements, 4.65 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5156, 0.14108, -0.047142, -0.022007, 0.050321, 0.013333, -0.084347, 0.076741, -0.030122, 0.0044481),
    2: (3.3087, -0.043902, -0.13428, 0.74113, -1.6519, 2.0955, -1.6079, 0.73726, -0.18609, 0.019851),
    3: (73.6247, -0.13038, 0.21092, -0.15483, 0.084101, -0.14328, 0.26223, -0.23151, 0.097176, -0.01588),
    4: (2.1715, -0.10103, 0.38163, -1.0658, 2.6035, -4.2282, 4.2142, -2.3595, 0.62005, -0.038696),
    5: (96.8775, -0.10252, 0.22099, -0.83323, 1.8681, -2.5705, 2.0546, -0.83519, 0.093631, 0.024271),
    6: (0.0, -0.13723, -0.055431, 0.57003, -1.5423, 2.2909, -2.131, 1.24, -0.40999, 0.058123),
    7: (0.0, -0.21235, 0.02059, 0.2894, -0.57687, 0.54523, -0.31682, 0.13942, -0.045529, 0.0071101),
    8: (-18.0873, -0.16898, 0.073954, -0.051325, 0.10306, -0.16937, 0.15014, -0.071562, 0.017592, -0.001757),
    9: (0.0, -0.0028285, -0.13987, 0.23488, -0.27665, 0.20977, -0.10034, 0.029007, -0.0045662, 0.00029802),
    10: (-1.4911, 0.034545, -0.039847, 0.025818, -0.01888, 0.01237, -0.0046297, 0.00092888, -9.4585e-05, 3.8501e-06),
    11: (-0.9324, -0.18914, 0.13479, -0.086697, 0.04136, -0.012112, 0.0021397, -0.00022429, 1.2892e-05, -3.1367e-07),
    12: (-17.443, -0.064664, 0.022048, -0.0052282, 0.00055785, 4.7415e-05, -2.2541e-05, 2.8686e-06, -1.6713e-07, 3.7843e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7433, 0.7629, 1.55),  # 1
    (7.1799, 0.0939, None),
    (13.6417, 0.2332, 1.67),
    (4.211, 0.3292, None),
    (14.9286, 0.5526, 1.55),  # 5
    (107.9148, 0.1252, None),
    (15.8549, 0.2969, 1.67),
    (19.6824, 0.3795, None),
    (-100.0, 0.5674, 1.55),
    (-2.4148, 0.5536, None),  # 10
    (-5.6139, 0.5049, 1.55),
    (2.1098, 0.6236, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2778, None),  # 14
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
