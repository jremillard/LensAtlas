"""Miniature camera lens, 6 elements, 1.88 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.094  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.23663, -0.47411, 0.41424, -0.26264, 0.06926, 0.0),
    2: (0.49242, 0.44831, 0.30393, -5.20069, 24.48526, -56.51473, 57.85727),
    3: (-9.53849, -0.03549, -0.02961, -3.38233, 13.44525, -28.45593, 17.00391),
    4: (0.0, -0.36946, 0.07024, -8.98445, 77.70318, -301.67514, 434.10949),
    6: (33.57819, -0.17827, -0.42554, -0.17918, 1.4665, 3.79797, -7.90195),
    7: (1.52801, -0.26747, 1.96969, -8.29799, 16.94214, -16.55468, 6.25737),
    8: (0.0, -0.75301, 1.68773, -3.47642, 5.15225, -3.94199, 0.60685),
    9: (1.29319, -0.56758, 0.70244, -0.78779, 0.54562, -0.26362, 0.02586),
    10: (3.38076, 0.27235, -0.08416, -0.35635, 0.96348, -0.88125, 0.32409),
    11: (-0.89629, 0.54443, -0.72668, 0.87632, -0.84386, 0.58734, -0.16122),
    12: (-10.25915, 0.08289, -0.23063, 0.15164, -0.0509, 0.00939, -0.00076),
    13: (-4.07853, -0.02992, -0.05333, 0.04139, -0.01489, 0.00269, -0.0002),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.38858, 0.2, 1.53175),  # 1
    (1.35189, 0.19965, None),
    (3.12997, 0.2887, 1.5441),
    (-6.21263, 0.0, None),
    (0.0, 0.14018, None),  # 5
    (4.60197, 0.4, 1.5441),
    (-1.7057, 0.05119, None),
    (4.42167, 0.20425, 1.65041),
    (1.58014, 0.25963, None),
    (-2.26505, 0.69466, 1.5441),  # 10
    (-0.65152, 0.1, None),
    (0.96313, 0.30677, 1.63916),
    (0.4948, 0.5, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.51659, None),  # 15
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
