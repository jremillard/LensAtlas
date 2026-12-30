"""Miniature camera lens, 4 elements, 1.06 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.053  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-14.879, 2.0739, -33.903, 370.44, -9087.2, 70957.0, -386020.0, 608920.0),
    3: (4.0589, -4.7131, 36.635, -1040.7, 13786.0, -85787.0, 211590.0, -32749.0),
    4: (-0.62519, -4.0068, 141.8, -1670.9, 16003.0, -77506.0, 193700.0, -215070.0),
    5: (-0.051561, -4.5455, 115.98, -1288.1, 8816.2, -32984.0, 57657.0, 11620.0),
    6: (53.334, 2.5962, -16.608, 137.08, -4691.9, 52351.0, -269230.0, 544700.0),
    7: (-9.0676, 5.3604, -80.288, 837.45, -5043.5, 14232.0, -4297.3, -39531.0),
    8: (-11.31, -0.01517, -75.712, 865.5, -4789.2, 13252.0, -12707.0, -8129.5),
    9: (-4.8111, -3.9882, 16.202, -41.44, 32.57, 71.844, -136.9, -24.38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.014, None),  # 1
    (0.787, 0.294, 1.54),
    (-0.919, 0.1, None),
    (-0.307, 0.16, 1.64),
    (-0.575, 0.02, None),  # 5
    (-5.621, 0.176, 1.54),
    (-0.506, 0.021, None),
    (0.643, 0.15, 1.64),
    (0.351, 0.357, None),
    (0.0, 0.145, 1.52),  # 10
    (0.0, 0.1, None),  # 11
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
