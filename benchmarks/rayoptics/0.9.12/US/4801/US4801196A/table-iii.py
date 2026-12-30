"""Wide angle projection television lens, 60.4 mm F/1.3, table III. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.934e-07, 1.373e-10, 1.155e-13, 3.658e-17, -1.159e-21, -6.584e-24),
    2: (0.01, 1.331e-06, 5.398e-10, 2.896e-13, -4.713e-17, 1.012e-19, 2.241e-22),
    3: (0.0, -1.406e-06, -1.483e-10, 2.898e-13, 5.695e-16, 4.875e-19, -3.747e-22),
    4: (-1.0, -1.758e-07, -7.773e-11, 1.598e-13, 2.485e-16, 1.691e-19, 6.309e-23),
    5: (-1.0, 7.76e-07, 3.204e-10, -1.895e-13, -2.684e-16, -1.408e-19, 1.588e-22),
    6: (0.0, -4.956e-07, -4.122e-10, -1.718e-13, -6.347e-16, 5.225e-19, -7.378e-23),
    7: (-1.0, -6.589e-06, -8.723e-10, -7.774e-12, 5.907e-15, -1.019e-18, -3.378e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (246.76, 6.243, 1.491),  # 1
    (92.505, 67.852, None),
    (222.727, 25.035, 1.491),
    (-61.535, 0.016, None),
    (79.276, 21.064, 1.491),  # 5
    (-1551.181, 47.784, None),
    (-134.5, 2.0, 1.491),
    (0.0, 9.125276, None),  # 8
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
