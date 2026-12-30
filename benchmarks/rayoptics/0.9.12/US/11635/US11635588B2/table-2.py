"""Wide-angle lens, 6 elements, 4.61 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.002, -0.0042297, 0.031168, -0.096676, 0.18335, -0.20947, 0.14101, -0.052575, 0.00904, -0.00054036),
    2: (0.0, -0.032159, 0.0046612, -0.082453, 0.29075, -0.57862, 0.70512, -0.51864, 0.21035, -0.036072),
    3: (23.3555, -0.051597, 0.059104, -0.22228, 0.90445, -1.9947, 2.6262, -2.0573, 0.88559, -0.16083),
    4: (0.5243, -0.016125, 0.083187, -0.22424, 0.80182, -1.5797, 1.8614, -1.2318, 0.38025, -0.016699),
    5: (9.2895, -0.044936, -0.018022, 0.0777, -0.67044, 2.1361, -3.84, 4.0361, -2.3268, 0.57336),
    6: (-19.4268, -0.04786, -0.017929, 0.1976, -0.90594, 1.9839, -2.6132, 2.0719, -0.91612, 0.175),
    7: (99.0, -0.10141, -0.046538, 0.27557, -0.65332, 0.98528, -0.9439, 0.54532, -0.17521, 0.02362),
    8: (99.0, -0.059675, -0.14969, 0.43466, -0.68029, 0.68619, -0.42021, 0.1482, -0.02745, 0.0020391),
    9: (-36.2477, 0.063373, -0.1117, 0.014644, 0.073567, -0.085461, 0.046657, -0.013943, 0.0021856, -0.00014044),
    10: (99.0, 0.12512, -0.16595, 0.10651, -0.04597, 0.013428, -0.0025893, 0.0003154, -2.2086e-05, 6.8195e-07),
    11: (-0.7135, -0.098712, -0.0091777, 0.014565, -0.0041604, 0.00062442, -5.5446e-05, 2.8632e-06, -7.5314e-08, 6.5322e-10),
    12: (-1.0271, -0.1805, 0.090197, -0.041517, 0.013172, -0.0026922, 0.00034767, -2.7367e-05, 1.198e-06, -2.2363e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6106, 0.8098, 1.55),  # 1
    (4.9687, 0.1287, None),
    (18.1131, 0.25, 1.67),
    (5.9783, 0.2155, None),
    (8.1919, 0.2937, 1.55),  # 5
    (8.7443, 0.1809, None),
    (23.4639, 0.2849, 1.65),
    (1025.0, 0.538, None),
    (19.324, 0.6668, 1.67),
    (36.5294, 0.1356, None),  # 10
    (3.412, 0.7459, 1.64),
    (1.7788, 0.4242, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4189, None),  # 14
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
