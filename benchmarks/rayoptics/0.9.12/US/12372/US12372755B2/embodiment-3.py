"""Miniature camera lens, 5 elements, 1.62 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.082  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-2.6196, -0.10661, 16.967, -495.59, 8152.6, -81893.0, 505630.0, -1865400.0, 3697200.0, -2866200.0),
    3: (-87.251, 0.39093, -33.19, 749.77, -11041.0, 100470.0, -578870.0, 2060500.0, -4135300.0, 3592600.0),
    4: (-75.271, -0.49431, -13.635, 187.39, -1970.6, 12661.0, -55610.0, 161510.0, -229550.0, 68281.0),
    5: (-56.175, 1.1488, -24.737, 276.42, -2085.4, 10282.0, -33612.0, 70516.0, -85020.0, 44415.0),
    6: (-13.333, 0.44469, -18.519, -1341.9, -1341.9, 5414.9, -12586.0, 11209.0, 11216.0, -22285.0),
    7: (7.9505, 0.23154, -12.666, 130.94, -918.88, 3907.5, -9887.4, 13676.0, -7466.9, -752.67),
    8: (-5.6468, 0.44962, -1.5034, -5.8243, 146.5, -1033.8, 3493.5, -6150.6, 5488.3, -1998.6),
    9: (-3.2055, -0.25732, -0.41187, -2.301, 59.135, -200.68, 307.24, -247.71, 100.75, -15.545),
    10: (-59.889, -0.42998, -4.0901, 24.892, -72.241, 126.65, -137.17, 89.173, -31.733, 4.7098),
    11: (-4.3364, -0.88801, 2.005, -3.5356, 4.5004, -4.0637, 2.4749, -0.93805, 0.19176, -0.014992),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.07, None),  # 1
    (1.015, 0.27, 1.54),
    (2.77, 0.11, None),
    (3.016, 0.18, 1.67),
    (1.764, 0.07, None),  # 5
    (2.175, 0.22, 1.54),
    (3.117, 0.1, None),
    (-3.756, 0.41, 1.54),
    (-0.418, 0.03, None),
    (1.301, 0.23, 1.54),  # 10
    (0.331, 0.35, None),
    (0.0, 0.15, 1.52),
    (0.0, 0.24, None),  # 13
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
