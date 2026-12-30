"""Camera lens, 6 elements, 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.61773, 8.6874e-05, -1.0583e-05, -7.9639e-07, -2.2904e-08, 2.0408e-10, 7.6155e-11, 1.2628e-11, -2.6909e-13, -2.5432e-14),
    2: (99.0, 0.00015795, -4.4744e-06, -2.406e-07, -2.7295e-08, -1.0404e-09, 3.6812e-11, -1.541e-11, -1.6348e-13, 1.3512e-13),
    3: (96.622, -0.00014975, 1.6678e-05, -5.9954e-07, -9.4857e-08, -9.1312e-09, -4.8547e-10, -4.8694e-12, 2.6474e-12, 2.477e-13),
    4: (0.0, -0.00088221, -4.81e-05, -1.7409e-07, 1.4706e-07, -6.2382e-09, -3.2787e-09, -4.9947e-10, -2.6233e-11, 7.0474e-12),
    5: (0.0, -0.00057269, -4.9634e-05, -8.0018e-07, 3.5719e-07, 4.125e-08, 7.5936e-09, 5.6394e-10, -6.4556e-12, -1.5393e-11),
    6: (-0.06992, -0.00078328, -3.0864e-05, -9.6212e-07, 1.3966e-08, 1.2883e-07, 2.7155e-08, 3.3196e-09, -3.4625e-11, -1.2811e-10),
    7: (0.32611, -0.00088952, 0.00011874, 9.9134e-06, 3.0292e-06, 2.9743e-07, 3.055e-08, 2.2328e-09, -1.5768e-10, -1.2146e-10),
    8: (-1.0396, -0.00044342, 2.0523e-05, 2.6861e-05, 5.7647e-06, 3.7394e-07, 1.6823e-08, 3.6798e-10, -4.6988e-10, 3.8515e-11),
    9: (-1.9697, -0.001738, -0.00010126, -3.9424e-06, -2.2515e-06, -4.0516e-07, -2.4724e-08, -7.7085e-10, -4.0421e-10, 2.4638e-10),
    10: (1.1656, -0.0014565, 0.0003544, -2.2367e-05, -6.0554e-06, 9.3887e-08, -3.3051e-08, -7.7494e-10, -4.5377e-10, 2.8143e-10),
    11: (-8.4362, -0.0042986, 5.0628e-05, 1.5469e-05, 4.4075e-07, -2.9788e-08, -4.5808e-09, -1.282e-10, -3.4651e-13, 1.6649e-12),
    12: (-6.8218, -0.0040917, 1.3189e-05, 1.175e-05, 1.4933e-07, -2.7912e-08, -2.0148e-09, 1.3552e-10, -1.0375e-11, 6.2658e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.88812, 2.0, 1.537),  # 1
    (-183.206, 0.035, None),
    (40.5003, 0.65, 1.646),
    (4.74071, 1.5, None),
    (4.28847, 0.811, 1.679),  # 5
    (5.06051, 0.103, None),
    (5.12924, 0.763, 1.537),
    (6.57698, 0.827, None),
    (6.73404, 0.8, 1.646),
    (6.00505, 2.468, None),  # 10
    (5.18474, 0.892, 1.537),
    (4.5389, 4.024, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.541, None),  # 14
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
