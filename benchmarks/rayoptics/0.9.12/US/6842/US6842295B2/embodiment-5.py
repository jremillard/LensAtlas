"""Miniature camera lens, 2 elements, 2.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.73784, 0.00670437, 0.00551845, -0.00392123, -0.000555102),
    2: (-0.616112, -0.151962, 0.0201089, 0.000170547, -0.000347513),
    3: (-1.307421, -0.0433825, 0.0170826, -0.00298983, 2.01933e-05),
    4: (-0.641191, 0.203103, -0.0588102, 0.00621637, -0.000228695),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.7504, 2.0, 1.52876),  # 1
    (2.0368, 0.1, None),
    (1.1267, 1.8, 1.52876),
    (-4.1703, 1.778, None),  # 4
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
