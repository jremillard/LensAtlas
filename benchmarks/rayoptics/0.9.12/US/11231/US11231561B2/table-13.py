"""Wide-angle lens, 8 elements, 1.561 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003193416, 9.554737e-05, -1.084261e-06, -1.62367e-08, 0.0, 0.0),
    4: (-0.5946923, 0.001097151, -0.001140715, -2.692835e-06, 0.0, 0.0, 0.0),
    5: (0.0, 0.005392646, -0.000212812, 0.0001109395, 0.0, 0.0, 0.0),
    6: (0.0, 0.008431665, -0.001865906, 0.001096699, -0.0001324815, 0.0, 0.0),
    9: (0.0, -0.008000093, -0.0007418117, -0.0003789986, 0.0, 0.0, 0.0),
    10: (-0.007678857, 0.005197852, -0.000433663, 4.24871e-05, 0.0, 0.0, 0.0),
    11: (0.0, 0.002699705, 0.0002101115, 0.0, 0.0, 0.0, 0.0),
    12: (-0.1112244, 0.007904455, 0.0002555279, 6.614624e-05, 0.0, 0.0, 0.0),
    13: (-0.1112244, 0.01090446, 0.0002555279, 6.614624e-05, 0.0, 0.0, 0.0),
    14: (0.0, 0.02373828, -0.004431287, 0.0006352887, -3.096743e-05, 0.0, 0.0),
    15: (0.0, 0.01150292, -0.002334855, 5.901769e-05, 0.0, 0.0, 0.0),
    16: (0.0, -0.01317595, 0.00400107, -0.0009673882, 9.604736e-05, -3.354162e-06, 1.175249e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.907, 1.0, 1.804),  # 1
    (4.399, 2.475, None),
    (15.517, 1.25, 1.545),
    (1.868, 1.702, None),
    (40.237, 2.536, 1.661),  # 5
    (-6.709, 0.622, None),
    (0.0, 0.03, None),
    (0.0, 0.56, None),
    (-21.799, 1.863, 1.553),
    (-2.541, 0.184, None),  # 10
    (19.877, 1.645, 1.661),
    (2.818, 0.02, 1.502),
    (2.818, 2.995, 1.545),
    (-3.999, 0.1, None),
    (-10.662, 0.63, 1.545),  # 15
    (-86.2, 0.1, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.592, None),  # 18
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
