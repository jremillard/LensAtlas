"""Miniature camera lens, 6 elements, 2.95 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, -0.1594326, 0.102029578, 0.274633818, -1.31769106, 3.03391766, -3.95992108, 2.9562227, -1.19288565, 0.20136826),
    3: (0.0, -0.70480677, 3.37942519, -12.271402, 30.700912, -49.5310983, 49.0524779, -26.9475712, 5.23673011, 0.0),
    4: (-4.79165607, -0.58338622, 3.89758811, -16.8240139, 50.692524, -107.463566, 156.048015, -147.796967, 82.0831403, -20.274749),
    5: (2.34301052, 0.112268061, -1.01693249, 3.22970605, -6.60856209, 8.94006738, -7.9414022, 4.1954644, -1.00939748, 0.0),
    6: (-98.9449255, 0.229483454, -2.44622768, 9.60896995, -24.3491879, 47.0177542, -62.2508146, 53.8311519, -26.9075637, 5.8418333),
    7: (-3.19764536, -0.26462945, 0.708083997, -2.35062614, 6.84124129, -12.2767522, 12.758298, -6.97983309, 1.49800914, 0.023483739),
    8: (0.0, -0.18326551, 0.603328603, -2.87006608, 9.40609804, -20.6084543, 29.5999303, -26.804514, 14.0127885, -3.23285377),
    9: (-1.76527296, -0.21246482, 0.381465005, -1.01998363, 2.02113194, -3.21474974, 4.21331717, -3.68479779, 1.93029247, -0.4398883),
    11: (-6.38794849, -0.25726278, 0.550212252, -0.79331071, 0.842440155, -0.45868595, 0.060556208, 0.048550651, -0.0217377, 0.002694539),
    12: (-1.6583674, -0.45671332, 0.430877666, -0.32242053, 0.183114531, -0.06789434, 0.015392885, -0.00200883, 0.000131866, -2.93e-06),
    13: (-3.83009592, -0.25625008, 0.269941086, -0.20985113, 0.113382447, -0.04163585, 0.010068245, -0.00151707, 0.000128147, -4.62e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (0.0, 0.25, 1.6504),
    (23.652, 0.025, None),
    (1.9, 0.664, 1.54401),
    (-2.8, 0.025, None),  # 5
    (2.819, 0.21, 1.6504),
    (1.269, 0.424, None),
    (37.501, 0.301, 1.61444),
    (21.478, 0.159, None),
    (-6.593, 0.489, 1.54401),  # 10
    (-1.065, 0.301, None),
    (2.461, 0.34, 1.5348),
    (0.775, 0.412, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.45, None),  # 15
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
