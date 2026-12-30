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
    6: (-1.0, 0.0070849026, -0.0011161414, 0.00041199411, -0.0008449101, -0.00016439126, 3.5292725e-05, 1.4339604e-05, 8.1339637e-06),
    7: (-1.0, 0.0038823009, -0.0013661888, -0.002974652, 0.00066917489, 0.00024382636, -0.00026634264, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.00014179684, -0.0063770267, 0.00042527663, -0.00024507134, -7.2971234e-05, 2.0150563e-05, 2.0998427e-06, -1.7086546e-05),
    10: (-1.0, 0.0014843454, 0.0041513434, 0.00027517207, -0.00016896413, -4.6235487e-05, 7.4795422e-05, 0.0, 0.0),
    11: (-1.0, -0.0040326765, 0.008792726, 0.0011829809, -0.0021535396, -0.00089978097, 0.00037021554, 0.0, 0.0),
    12: (-1.0, -0.017022207, 0.015648395, -0.0055649359, -0.0016458331, -0.00022883928, 0.00013067762, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.3898, 1.00005, 1.5891),  # 1
    (3.2332, 1.70769, None),
    (9.1787, 3.00019, 1.883),
    (-5.5515, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-4.6887, 0.7, 1.6336),
    (6.9776, 0.15, None),
    (3.8181, 2.30004, 1.5339),
    (-3.837, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-11.7003, 0.6, None),
    (-10.8067, 0.7, 1.6336),
    (0.0, 3.0, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.41381, None),  # 15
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
