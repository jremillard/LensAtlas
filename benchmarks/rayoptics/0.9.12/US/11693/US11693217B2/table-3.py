"""Wide-angle lens, 5 elements, 2.14 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4053800000000.0, -0.014953, -0.00059509, -1.3022e-06, -8.0341e-06, -2.1368e-05, -1.6395e-05, 1.0783e-05, -1.4734e-05, -1.1643e-05),
    2: (2.8916, -0.052224, 0.0027239, -0.00034343, 1.7539e-05, -8.3347e-06, -7.0154e-06, -3.7365e-06, -1.5175e-06, -1.4702e-07),
    3: (-33.1818, -0.09272, 0.018806, -0.0001772, -0.00069077, 0.00015341, 6.6936e-05, 1.1872e-05, 2.1428e-05, 1.6833e-06),
    4: (-7.2754, -0.049653, 0.012569, -0.0023173, -0.0011164, -8.1411e-05, -0.00017703, -7.4297e-05, -5.3118e-05, -3.4534e-05),
    5: (-37.4143, 0.056451, 0.016635, -0.0039482, 0.00054994, 0.0001715, -8.4264e-05, -9.8585e-06, -2.9744e-05, 8.1853e-06),
    6: (-0.3931, 0.075277, 0.11647, -0.020712, 0.0043999, -0.0028999, 0.0019648, -0.00036714, 0.00012699, -1.6103e-05),
    7: (0.5443, -0.073051, 0.12384, -0.014008, -0.0010817, -0.00068132, 0.0017914, -0.00080244, 0.00014921, -1.9515e-07),
    8: (-0.5053, 0.72623, -3.028, 5.1176, -4.7494, 4.4404, -5.0478, 4.0384, -1.6913, 0.2799),
    9: (-2.6613, -1.287, 0.24019, 0.00050542, -0.024385, -0.017282, -0.0023145, 0.0033958, 0.00071231, -0.00096672),
    10: (-3.1347, -0.97022, 0.09652, -0.011715, -0.0033133, 0.0023118, -0.011275, -0.00082141, -0.0043683, -5.9503e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-43.1295, 0.4319, 1.55),  # 1
    (-1.8318, 0.1947, None),
    (2.4813, 0.3474, 1.68),
    (1.9215, 0.1801, None),
    (-2.1062, 0.7436, 1.55),  # 5
    (-0.8976, 0.059, None),
    (-1.3142, 0.15, 1.67),
    (-1.0979, 0.0986, None),
    (0.7861, 0.2888, 1.54),
    (0.4472, 0.6943, None),  # 10
    (0.0, 0.1878, 1.52),
    (0.0, 0.1568, None),  # 12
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
