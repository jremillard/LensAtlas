"""Projection television lens, 106.061 mm F/1.15, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-105.058, -8.85701e-09, -4.18169e-13, -1.4281e-15, 1.9759e-20),
    2: (171.773, 5.48652e-08, 2.24762e-11, -4.70651e-15, 2.79996e-19),
    3: (-0.099413, -5.08379e-08, 2.23594e-11, -1.49012e-14, 4.30892e-18),
    4: (-1014.5, 5.44324e-07, 7.39177e-12, 5.61455e-15, 2.03552e-18),
    7: (-0.162178, -4.45342e-06, 3.3069e-09, -1.92313e-12, 2.46073e-16),
    8: (-153904.0, -1.07453e-06, 1.03154e-09, -3.63398e-13, 4.70098e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1370.0, 8.91, 1.49383),  # 1
    (1151.265, 112.0, None),
    (65.742, 21.0, 1.49383),
    (1159.807, 9.94, None),
    (374.412, 13.5, 1.59143),  # 5
    (-192.558, 57.25, None),
    (-53.484, 4.0, 1.49383),
    (-5412.695, 18.96, None),
    (0.0, 11.3, 1.50701),  # 9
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
