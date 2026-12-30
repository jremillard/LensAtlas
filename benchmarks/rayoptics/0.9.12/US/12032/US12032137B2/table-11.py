"""Camera lens, 5 elements, 18.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.96  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6998, 0.0006911, 7.6124e-06, 2.8876e-06, -5.126e-06, 1.6496e-06, -2.8878e-07, 2.6193e-08, -1.1347e-09, 1.828e-11),
    2: (-9.0931, 0.0029203, -0.00020154, -9.1318e-05, 7.4141e-05, -2.7765e-05, 5.304e-06, -5.4109e-07, 2.8244e-08, -5.9362e-10),
    3: (-22.1313, -0.0050394, 0.0017772, -0.00013894, -1.8143e-05, -3.115e-06, 2.3015e-06, -3.5155e-07, 2.2352e-08, -5.2368e-10),
    4: (-1.9316, -0.0091556, 0.0009495, 0.0011025, -0.00064408, 0.00022215, -5.7007e-05, 9.9326e-06, -1.0015e-06, 4.3149e-08),
    5: (-6.6794, 0.00074071, -0.003413, 0.0015151, -0.00042298, 0.00014506, -6.0992e-05, 1.5931e-05, -2.1105e-06, 1.1043e-07),
    6: (5.6702, 0.0074108, -0.021254, 0.015771, -0.0055133, 0.00070482, 0.00011047, -5.0394e-05, 6.4895e-06, -2.9757e-07),
    7: (58.6189, -0.00081417, -0.017069, 0.015708, -0.0058199, 0.00071505, 0.0001605, -6.7861e-05, 8.9115e-06, -4.2246e-07),
    8: (1.1419, -0.009349, 0.0042649, -0.0006332, -1.4359e-05, 4.6114e-05, -1.3987e-05, 2.4892e-06, -3.0609e-07, 1.9472e-08),
    9: (-3.8374, -0.0068737, 0.00067877, -8.0045e-05, 5.2168e-05, -1.9357e-05, 4.0276e-06, -4.3924e-07, 1.9707e-08, -3.4246e-11),
    10: (-57.5173, 0.007323, -0.0057929, 0.0027688, -0.0010268, 0.00028326, -5.4415e-05, 6.7887e-06, -4.9048e-07, 1.5498e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.878, 1.85, 1.54),  # 1
    (-9.9218, 0.2326, None),
    (-8.133, 0.8318, 1.62),
    (6.495, 0.9106, None),
    (6.3969, 1.03, 1.68),  # 5
    (32276.6923, 0.04, None),
    (22.1325, 1.12, 1.62),
    (4.9694, 2.6077, None),
    (7.2348, 1.4, 1.54),
    (7.8046, 7.3054, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.2006, None),  # 12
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
