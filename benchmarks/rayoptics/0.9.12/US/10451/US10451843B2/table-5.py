"""Miniature camera lens, 6 elements, 2.55 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.063109375, 0.05824286, 0.062987192, -0.204234637, 0.262854686, -0.172614924, 0.054270428, -0.006459795),
    2: (0.0, -0.177472658, 0.211048904, 0.025596129, -0.178830828, -0.102049007, 0.507653337, -0.307690586, 0.0),
    4: (-0.890088269, -0.130144075, 0.146600382, -0.127237687, -2.106855696, 8.647610755, -13.78132494, 7.877381376, 0.0),
    5: (-227.6024653, -0.398984316, 1.453199196, -6.051887755, 16.2680503, -27.53115934, 28.59088365, -17.47394254, 5.164732533),
    6: (-0.458974641, -0.143410862, -0.352163083, 2.250341826, -6.742274128, 12.8111951, -13.31632796, 5.649760182, 0.0),
    7: (-8.439082258, 0.191169221, -0.412868056, 0.740963997, -0.49441815, 0.044235924, 0.168040104, 0.0, 0.0),
    8: (0.0, -0.202025722, 0.299115085, -1.70301562, 5.661161437, -11.48325642, 12.04686267, -4.443239625, 0.0),
    9: (1.042593219, -0.321010151, 0.014808152, 2.409532092, -6.811754679, 8.146891651, -4.231131747, 0.752398149, 0.0),
    10: (-1.875630227, -0.357749865, 1.462311519, -0.108512138, -8.04721074, 17.05178564, -14.13131038, 4.252532202, 0.0),
    11: (-0.69940541, 0.293021938, 1.321703045, -3.200900142, 3.659886245, -2.055494372, 0.575432746, -0.052326846, 0.0),
    12: (-20.32553299, 0.195778013, -0.679941295, 0.691277598, -0.440888998, 0.187785282, -0.045018201, 0.004361408, 0.0),
    13: (-8.455243416, 0.046944544, -0.179383957, 0.135035532, -0.057518695, 0.013952568, -0.001752998, 8.59e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-25.252, 0.258, 1.5441),  # 1
    (7.009, 0.25, None),
    (0.0, -0.079, None),
    (1.457, 0.585, 1.5441),
    (-3.782, 0.025, None),  # 5
    (2.26, 0.207, 1.65038),
    (1.268, 0.329, None),
    (-500.0, 0.418, 1.5441),
    (-1.953, 0.213, None),
    (-0.547, 0.271, 1.65038),  # 10
    (-0.649, 0.025, None),
    (1.381, 0.529, 1.5348),
    (0.983, 0.223, None),
    (0.0, 0.142, 1.5168),
    (0.0, 0.703, None),  # 15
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
