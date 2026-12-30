"""Miniature camera lens, 6 elements, 4.44 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.230954, 0.032335, 0.0350068, -0.0281403, 0.0890638, -0.0691502, 0.0326572, 0.0),
    2: (-1.0, 0.0695712, 0.0167078, 0.0589364, -0.195807, 0.131186, -0.0496493, 0.0),
    4: (-6.70753, -0.0710336, 0.106475, -0.261687, 0.045998, -0.125981, 0.084437, 0.0),
    5: (-1.0, -0.119385, 0.115354, -0.197764, -0.0145757, 0.0152088, -0.00231998, 0.0),
    6: (-10.0036, -0.310279, 0.111952, -0.122369, 0.0910576, -0.0153279, -0.00949352, 0.0),
    7: (-1.0, -0.301676, 0.186846, -0.127716, 0.0794166, -0.000412198, -0.00415937, 0.0),
    8: (-1.0, -0.112349, 0.08289, 0.00860958, -0.0195831, 0.00625457, -0.000881206, 0.0),
    9: (-1.59812, -0.0032363, 0.00323587, 0.00568423, 0.00170748, 0.000144754, 0.0, 0.0),
    10: (-2.1854, 0.0191544, 0.00575434, 0.000908754, 1.58522e-05, -5.50743e-05, 0.0, 0.0),
    11: (-0.720033, 0.0883555, -0.0346715, 0.0353721, -0.0109864, 0.00119917, -1.82235e-05, 0.0),
    12: (-1.20377, 0.126813, -0.0389842, 0.00754402, -0.00070666, 4.4128e-05, -5.20619e-06, -6.4001e-08),
    13: (-1.0, 0.094989, -0.0280884, 0.00264569, 7.16676e-05, -1.88415e-05, -2.78399e-06, 3.67008e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.64017, 0.646, 1.543),  # 1
    (17.2414, 0.093, None),
    (0.0, 0.007, None),
    (3.7201, 0.264, 1.607),
    (1.74221, 0.45, None),  # 5
    (-9.7937, 0.27, 1.65),
    (8.6878, 0.15, None),
    (-23.9012, 0.971, 1.535),
    (-0.94107, 0.388, None),
    (-0.86002, 0.32, 1.543),  # 10
    (-1.24648, 0.45, None),
    (-1.07874, 0.741, 1.543),
    (-1.94898, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.283, None),  # 15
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
