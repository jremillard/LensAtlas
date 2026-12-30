"""Small very wide-angle lens, 4 elements, 0.82 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.007105, 0.0001962, 1.277e-06, -1.423e-07),
    4: (-1.1252, 0.02963, -0.004267, -0.000411, 0.0),
    5: (-0.175, 0.03929, -0.008948, -3.234e-05, 0.0),
    8: (-1.8886, 0.03033, 0.003322, -0.01605, 0.009577),
    9: (-3.4541, -0.1654, 0.1743, -0.02653, 0.002574),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.31, 0.7, 1.5251),  # 1
    (4.048, 2.055, None),
    (-8.022, 0.7, 1.5251),
    (1.274, 0.595, None),
    (2.075, 4.457, 1.6073),  # 5
    (2.898, 0.202, None),
    (0.0, 0.4, None),
    (1.402, 2.424, 1.5251),
    (-0.875, 0.809, None),
    (0.0, 0.3, 1.5891),  # 10
    (0.0, 0.275, None),  # 11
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
