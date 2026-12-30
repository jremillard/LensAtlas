"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0011807208, -0.0022664654, 0.00058505295, -0.00068157326, -0.00010460876, 5.4869859e-05, 4.185572e-07, -6.800254e-07),
    7: (-1.0, -0.0016710377, -0.0024163653, -0.003211598, 0.00060945995, 0.00026274261, -0.0001633107, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 0.00043131541, -0.0063534613, 0.00052154368, -0.0001854254, -3.0253078e-05, 5.7547534e-05, 1.7405484e-05, -9.3018294e-06),
    10: (-1.0, 0.0011404314, 0.0042902452, 0.00019214242, -0.00022733727, -8.471312e-05, 3.6190757e-05, 0.0, 0.0),
    11: (-1.0, -0.0034548071, 0.0085786281, 0.0011273543, -0.0022078295, -0.00093682461, 0.00035757439, 0.0, 0.0),
    12: (-1.0, -0.01819355, 0.01555487, -0.0056688848, -0.001649196, -0.00019661625, 0.00017440672, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.4294, 1.00005, 1.6228),  # 1
    (3.0668, 1.73473, None),
    (6.3805, 3.7, 1.755),
    (-5.6095, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-10.3583, 0.7, 1.6518),
    (8.7374, 0.15, None),
    (4.2311, 2.30004, 1.5339),
    (-5.2195, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-22.1857, 0.6, None),
    (-9.9921, 0.70002, 1.6518),
    (0.0, 2.6, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.05292, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
