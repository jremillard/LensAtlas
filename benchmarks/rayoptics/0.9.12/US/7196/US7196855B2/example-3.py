"""Miniature camera lens, 3 elements, 3.676 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.764631, -0.00726845, -0.0569191, 0.0754296, -0.0447161, -0.00503649),
    2: (1.98965, 0.0179067, -0.00268448, -0.0625013, 0.0287093, 0.0),
    3: (-4.49258, -0.0642404, 0.0650987, -0.0681812, -0.014691, 0.0226546),
    4: (-0.334513, 0.0351242, 0.0114274, -0.00219831, -0.00188745, 0.000806597),
    5: (-3.31732, 0.014348, -0.00515036, -4.56345e-05, -0.000396209, 4.88822e-05),
    6: (-0.781942, -0.0553581, 0.0138043, -0.00521437, 0.000471073, 5.67539e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.424, 1.45, 1.497),  # 1
    (-2.712, 0.38, None),
    (-1.0, 0.84, 1.583),
    (-2.768, 0.12, None),
    (1.128, 0.82, 1.497),  # 5
    (1.693, 1.0, None),
    (0.0, 0.7, 1.5488),
    (0.0, 0.215045, None),  # 8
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
