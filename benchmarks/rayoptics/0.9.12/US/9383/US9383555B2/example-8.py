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
    6: (-1.0, 0.0073584099, -0.0012022179, 0.00040079151, -0.0008230787, -0.00015137045, 3.795684e-05, 1.2742579e-05, 5.8945849e-06),
    7: (-1.0, 0.0039563005, -0.0012729845, -0.0029471907, 0.000682918, 0.00031127315, -0.00031093561, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.00027538399, -0.006337384, 0.00045755584, -0.00021379193, -6.0046989e-05, 2.0460645e-05, -1.162074e-06, -1.9212624e-05),
    10: (-1.0, 0.0014926923, 0.0040928341, 0.00025325247, -0.0001811849, -5.2702831e-05, 7.2273602e-05, 0.0, 0.0),
    11: (-1.0, -0.003842754, 0.0087714589, 0.0011601513, -0.0021679564, -0.00091043567, 0.00036249149, 0.0, 0.0),
    12: (-1.0, -0.017054863, 0.015814036, -0.0055230468, -0.0016491985, -0.00023465369, 0.00012790563, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.6851, 1.00005, 1.5891),  # 1
    (3.1877, 1.79562, None),
    (8.8582, 3.00019, 1.883),
    (-5.6044, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-4.7799, 0.7, 1.6336),
    (6.9353, 0.15, None),
    (3.8606, 2.30004, 1.5339),
    (-3.8664, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-12.5956, 0.6, None),
    (-10.8953, 0.7, 1.6336),
    (0.0, 3.0, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.39636, None),  # 15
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
