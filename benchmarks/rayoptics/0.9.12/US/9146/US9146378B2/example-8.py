"""Wide-angle lens, 3 elements, 0.89 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.044  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2224, -1.3055, 0.55074, -28.141, 0.0, 0.0, 0.0, 0.0),
    2: (-20.696, -1.742, -0.7156, 28.621, 0.0, 0.0, 0.0, 0.0),
    4: (-6.9503, -4.7868, 21.451, -797.39, 19005.0, -94560.0, 0.0, 0.0),
    5: (-7.6226, -12.148, 126.27, -1244.3, 9159.5, -22990.0, 0.0, 0.0),
    6: (-0.99558, -5.6843, 21.53, -53.532, 83.998, -70.743, 20.601, 2.3995),
    7: (-3.9951, -1.6872, 4.3809, -7.3765, 4.6844, 3.4379, -2.5197, -2.6819),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.469, 0.247, 1.603),  # 1
    (-1.912, -0.004, None),
    (0.0, 0.228, None),
    (-0.408, 0.195, 1.586),
    (-0.353, 0.025, None),  # 5
    (0.469, 0.2, 1.586),
    (0.388, 0.22, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.198, None),  # 9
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
