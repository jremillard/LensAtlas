"""Miniature camera lens, 5 elements, 4.478 mm, f/1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.9998163, 0.0, 0.02650503, 0.0, -0.003270837, 0.0, 0.001967224, 0.0, -0.0005997777, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.0508058, 0.0, 0.008867462, 0.0, 0.01421405, 0.0, 0.001411518, 0.0, -0.0007341323, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.5737386, -0.003373727, -0.02241915, -0.001739734, 0.008690515, 0.005330798, -0.01188336, -8.629693e-05, 0.01519245, -0.001012525, -0.01097409, 4.796063e-05, 0.003794206, 0.0002990946, -0.0006739258),
    4: (-1.000009, -0.005840837, -0.02424666, -0.01134977, 0.004538245, 0.004060084, 0.0008225464, -0.001068835, -0.00151444, 0.001505388, 0.000796728, -0.0006822566, -0.001243065, 0.0007546759, 0.0),
    6: (-0.6346783, 0.0, -0.0567357, 0.0, 0.06224819, 0.0, -0.01939603, 0.0, 0.001787406, 0.0, 0.0009181866, 0.0, 0.007640397, 0.0, -0.006560572),
    7: (-0.3999957, 0.0, -0.1237392, 0.0, 0.1458603, 0.0, -0.1055094, 0.0, 0.07011924, 0.0, -0.02733026, 0.0, 0.005374008, 0.0, -0.0004454437),
    8: (-0.6569196, 0.0, -0.1322035, 0.0, 0.04766093, 0.0, -0.02190906, 0.0, 0.0035679, 0.0, 0.0002730962, 0.0, -0.0001110449, 0.0, -1.172026e-05),
    9: (-0.9148676, 0.0, -0.04586282, 0.0, 0.0005053016, 0.0, 0.000584379, 0.0, -0.0004116363, 0.0, -0.0003272174, 0.0, 0.0002102485, 0.0, -4.016296e-05),
    10: (-11.18019, 0.0, -0.1150474, 0.0, 0.03127311, 0.0, 0.002086232, 0.0, -0.001344912, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.483391, 0.0, -0.07450065, 0.0, 0.01222719, 0.0, -0.0004242155, 0.0, -4.442124e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.9151, 0.4, 1.4781),  # 1
    (3.5133, 0.2, None),
    (1.639, 1.451, 1.4714),
    (-6.7179, 0.25, None),
    (0.0, 0.415, None),  # 5
    (-2.2746, 0.746, 1.6317),
    (-5.2358, 0.426, None),
    (1.427, 0.458, 1.5311),
    (1.7514, 0.567, None),
    (2.0746, 0.495, 1.5311),  # 10
    (1.3911, 0.5, None),
    (0.0, 0.15, 1.5168),
    (0.0, 0.291, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
