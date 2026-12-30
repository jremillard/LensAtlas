"""Wide-angle lens, 2 elements, 0.281 mm, f/3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.014  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 6.3833, 60.877, 20.059, 205.64, -17292.0, -55077.0),
    3: (0.0, 34.041, 579.55, 12425.0, 776650.0, 49493000.0, 4116400000.0),
    4: (-3.3331, 2.1316, -150.54, -10588.0, -822160.0, -53972000.0, -2872000000.0),
    5: (2.9591, 17.724, 2076.2, -60037.0, -25347000.0, 3193400000.0, -57530000000.0),
    7: (-17.3616, -34.555, 2521.4, -120660.0, -11444000.0, 992940000.0, -16919000000.0),
    8: (-0.441331964, 13.219, 19.084, -3812.1, -53213.0, 1410500.0, 1360200.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.0, 0.148, 1.5311),
    (0.0, 0.064, None),
    (-0.43552, 0.167, 1.6349),
    (-0.24944, 0.03, None),  # 5
    (0.0, 0.099, None),
    (0.88007, 0.308, 1.5311),
    (-0.19526, 0.156, None),  # 8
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
