"""Wide-angle lens, 5 elements, 3.17 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.2036369, -0.1027382, -0.02890132, 0.3220201, -0.6085406, 0.5590523, -0.2730913, 0.0548535, 0.0),
    2: (0.0, 0.3910997, -0.6393995, 7.057725, -45.24275, 172.8866, -398.339, 547.3822, -414.1953, 132.5204),
    4: (0.0, 0.04112876, 0.2127359, -2.447244, 15.06254, -59.40363, 146.8708, -219.9139, 179.9968, -61.32163),
    5: (2.68922, 0.05359177, -0.1608627, -0.153892, 3.692266, -14.22307, 26.92309, -28.14618, 15.22085, -3.195518),
    6: (0.0, -0.01919698, -0.0341451, -0.9688873, 6.802519, -21.10755, 37.07169, -38.34899, 21.67325, -5.113873),
    7: (0.0, 0.02394079, -0.4542385, 2.388292, -7.720657, 16.24816, -21.66674, 17.59052, -7.96163, 1.547077),
    8: (6.669268, 0.05123214, -0.04116041, -0.3695194, 2.458662, -7.079874, 11.15118, -9.921908, 4.710847, -0.9346244),
    9: (-2.114392, 0.1239788, -0.6080077, 1.190722, -1.48722, 1.214813, -0.6435755, 0.2112916, -0.03867998, 0.00299289),
    10: (-1.0, 0.2480207, -0.7207634, 1.133071, -1.227196, 0.8913534, -0.4238459, 0.1241752, -0.02006101, 0.001358931),
    11: (-1.0, 0.2495185, -0.4512706, 0.4019315, -0.2228395, 0.0795999, -0.01818854, 0.002557105, -0.0002008775, 6.734281e-06),
    12: (-1.0, 0.0109807, -0.2150863, 0.2017835, -0.09010124, 0.02388321, -0.003988826, 0.0004146557, -2.458286e-05, 6.352365e-07),
    13: (-2.110535, -0.2000549, 0.1094592, -0.04361125, 0.01283545, -0.002690946, 0.0003823739, -3.453514e-05, 1.774445e-06, -3.927942e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.3609, 0.3275, 1.544),  # 1
    (2.9795, 0.4584, None),
    (0.0, -0.0313, None),
    (5.25, 0.6115, 1.544),
    (-1.9533, 0.025, None),  # 5
    (8.4074, 0.3008, 1.671),
    (4.1966, 0.3366, None),
    (-4.2902, 1.54, 1.535),
    (-1.1821, 0.0444, None),
    (0.0, 0.48, 1.671),  # 10
    (0.0, 0.272, None),
    (0.0, 0.595, 1.639),
    (1.4963, 0.6, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.33, None),  # 15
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
