"""Camera lens for phones, 5.98 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0016316775, -0.0045773514, 0.0037113681, -0.0011628219),
    3: (0.0, -0.015469874, -0.0038408094, 0.0081234202, -0.0026166386),
    4: (0.0, 0.0395901, 0.0155153, -0.0022936988, 0.00012468798),
    5: (0.0, 0.0015972376, 0.019844186, -0.0066591493, 0.0012334329),
    6: (0.0, -0.024595083, 0.0080551444, -0.0028181858, 0.0002417604),
    7: (0.0, 5.5409886e-05, -4.4338835e-05, -0.0005657834, 1.1837942e-05),
    8: (0.0, -0.031405149, 0.00014591649, -2.7462863e-05, 1.0070785e-05),
    9: (0.0, -0.023387984, -0.00048668057, 9.8341177e-05, 1.048872e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2730343, None),  # 1
    (2.457711, 1.536829, 1.53),
    (-5.097966, 0.393383, None),
    (-1.759531, 0.7999754, 1.585),
    (113.5613, 0.360614, None),  # 5
    (3.363778, 0.9950721, 1.53),
    (8.657823, 0.3417318, None),
    (3.737009, 1.292685, 1.585),
    (4.097, 0.3, None),
    (0.0, 1.0, 1.523),  # 10
    (0.0, 0.7067018, None),  # 11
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
