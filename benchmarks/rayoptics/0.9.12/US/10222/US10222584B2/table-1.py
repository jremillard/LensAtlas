"""Miniature camera lens, 4 elements, 2.25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-24.34877, 1.6459, -10.747, 63.811, -286.51, 833.83, -1412.4, 1029.3),
    2: (73.2023, -0.05702, -4.3241, 80.472, -881.25, 5228.1, -16082.0, 20051.0),
    4: (1.502403, -0.30865, 2.1703, -28.776, 200.77, -751.43, 1430.2, -1065.5),
    5: (-21.22605, -0.71265, 3.1537, -4.0139, -9.5999, 48.304, -76.003, 44.479),
    6: (-21.22605, -0.71265, 3.1537, -4.0139, -9.5999, 48.304, -76.003, 44.479),
    7: (-0.1907316, 0.042935, 0.13224, 0.021599, 0.063774, 0.13933, 0.19106, 0.0),
    8: (-2.963059, -0.54742, 0.17895, 0.46983, -0.66192, 0.39005, -0.11273, 0.013),
    9: (-2.034427, -0.69351, 0.81222, -0.66272, 0.38305, -0.15078, 0.035568, -0.0037158),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.20321, 0.34, 1.5441),  # 1
    (14.22956, 0.01, None),
    (0.0, 0.422, None),
    (-1.15624, 0.272, 1.6398),
    (-2.5, 0.0, None),  # 5
    (-2.5, 0.569, 1.5441),
    (-0.88285, 0.35, None),
    (0.75319, 0.219, 1.5441),
    (0.5322, 0.402, None),
    (0.0, 0.21, 1.5168),  # 10
    (0.0, 0.393, None),  # 11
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
