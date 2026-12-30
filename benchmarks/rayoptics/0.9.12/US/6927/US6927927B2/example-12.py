"""Miniature camera lens, 3 elements, 3.965 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.012129, 0.0031044, -0.0011652, 0.00019214),
    2: (0.0, 0.10276, 0.019545, -0.0073712, 0.055142),
    4: (0.0, 0.04595, 0.0047759, 0.0079466, -0.012984),
    5: (-0.88909, 0.12806, -0.070237, 0.026286, -0.0027364),
    6: (0.0, -0.085336, 0.025832, -0.0089579, 0.00067422),
    7: (-6.0, -0.052773, 0.017861, -0.0046675, 0.0004322),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.638, 1.569, 1.5834),  # 1
    (3.303, 0.394, None),
    (0.0, 0.2, None),
    (4.256, 2.649, 1.53048),
    (-1.065, 0.1, None),  # 5
    (19.154, 0.799, 1.5834),
    (1.266, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.761833, None),  # 9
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
