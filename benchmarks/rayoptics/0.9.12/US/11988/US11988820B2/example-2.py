"""Miniature camera lens, 6 elements, 5.55 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.03233871, -0.01484647, 0.08355385, -0.2547963, 0.4590966, -0.5131648, 0.3577434, -0.1515697, 0.03567442, -0.003582816),
    3: (0.7606351, -0.0518662, 0.017394, 0.00609884, 0.01762212, -0.06722885, 0.08153966, -0.0508537, 0.01643241, -0.002185003),
    4: (5.90879, -0.0748912, 0.05172956, -0.004673531, 0.04251395, -0.123515, 0.1437943, -0.08758874, 0.02803084, -0.003749564),
    5: (0.0, -0.02452849, 0.02412961, -0.01867043, 0.2304269, -0.5913814, 0.7412284, -0.5117322, 0.1874788, -0.02844761),
    6: (0.0, -0.0349441, -0.06433055, 0.2060416, -0.3717962, 0.3882758, -0.2397268, 0.08331836, -0.01451456, 0.001091005),
    7: (0.0, -0.06649977, 0.07246798, -0.16539, 0.2520674, -0.2528821, 0.1594535, -0.06041682, 0.01239756, -0.001017247),
    8: (-1.553611, -0.05523255, -0.0357003, 0.08545009, -0.08499485, 0.04772762, -0.01568296, 0.002748534, -0.0001929927, -4.66422e-07),
    9: (-1.586773, -0.04043741, -0.04305544, 0.06850446, -0.05470318, 0.02687104, -0.008358567, 0.001594069, -0.0001686053, 7.524603e-06),
    10: (0.0, 0.02635228, -0.03874174, 0.02129591, -0.008301484, 0.00212467, -0.0003304355, 2.993341e-05, -1.449735e-06, 2.888183e-08),
    11: (-6.364539, -0.009962407, 0.003372505, -0.004844856, 0.00301409, -0.0008400046, 0.0001261751, -1.071197e-05, 4.872424e-07, -9.284368e-09),
    12: (5.185613, -0.06333588, 0.009713245, 0.001200233, -0.0004919723, 6.16929e-05, -3.965909e-06, 1.325502e-07, -1.833075e-09, 0.0),
    13: (-8.047554, -0.04719555, 0.01375987, -0.003006842, 0.0004703956, -5.262e-05, 4.053971e-06, -2.013425e-07, 5.757646e-09, -7.169899e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.475, None),  # 1
    (2.0765, 0.736, 1.544),
    (6.0845, 0.1046, None),
    (6.2508, 0.28, 1.671),
    (3.957, 0.4519, None),  # 5
    (18.7937, 0.4196, 1.535),
    (18.5188, 0.3822, None),
    (4.8436, 0.3753, 1.639),
    (4.651, 0.4821, None),
    (-69.436, 0.8397, 1.535),  # 10
    (-1.9426, 0.4778, None),
    (-11.3465, 0.5129, 1.535),
    (1.9248, 0.3841, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.845, None),  # 15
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
