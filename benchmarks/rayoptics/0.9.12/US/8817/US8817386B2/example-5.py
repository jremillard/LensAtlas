"""Miniature camera lens, 4 elements, 3.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.97513, 0.320444, -0.303459, -0.0683764, 0.638973, -1.33774, 0.644353, -0.039897),
    2: (1.0, -0.12873, 0.271816, -0.738348, 1.58585, -3.31141, 2.83339, -0.00393323),
    4: (0.0, 0.00879167, 0.365977, -0.114796, -1.70676, 5.08156, -4.36121, -7.5449e-09),
    5: (-9.9447, 0.206739, 0.12174, 0.260298, -0.633331, 1.61095, -0.8589, 1.89697e-08),
    6: (-0.767731, -0.194611, -0.155047, -0.405759, 2.23648, -1.76246, 0.712092, -0.00102756),
    7: (-0.681939, -0.0512579, 0.0986701, -0.461014, 0.662726, -0.0224901, -0.0875307, -0.0714675),
    8: (1.0, -0.121926, 0.038336, 0.00703854, -0.00610138, 0.00123671, -8.54871e-05, 0.0),
    9: (-0.375124, -0.175945, 0.0738064, -0.0266234, 0.00648922, -0.000898422, 5.25004e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.27643, 0.497, 1.544),  # 1
    (-16.5157, -0.013, None),
    (0.0, 0.044, None),
    (-17.61, 0.284, 1.634),
    (3.1275, 0.565, None),  # 5
    (-1.08334, 0.459, 1.544),
    (-0.94471, 0.83, None),
    (-25.1604, 0.371, 1.535),
    (2.78929, 0.6, None),
    (0.0, 0.2, 1.516),  # 10
    (0.0, 0.415, None),  # 11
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
