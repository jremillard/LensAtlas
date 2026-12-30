"""Zoom lens, 25 elements, 1 to 20 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.05  # no value depends on it

POSITIONS = {  # d11, d20, d23, d44
    1: (0.08, 6.74, 0.54, 0.9065592),
    2: (2.85, 3.57, 0.93, 0.917844),
    3: (4.47, 1.69, 1.19, 0.9171417),
    4: (6.16, 0.43, 0.76, 0.9245977),
    5: (6.47, 0.73, 0.16, 0.8947535),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (8.589, -3.026e-05, 0.003889, 7.506e-05, -0.0006685, -0.0002698, 0.0001869, 0.0004075, -0.0001344, -0.000161, 6.539e-05),
}  # fmt: skip


def rows(d11, d20, d23, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-30.1125, 0.21951, 1.75453),  # 1
        (28.326, 0.80928, None),
        (56.8148, 0.21951, 1.81264),
        (14.9249, 1.69238, 1.6052),
        (-19.2336, 0.91378, None),  # 5
        (14.8215, 0.91117, 1.49845),
        (599.6105, 0.01829, None),
        (12.8169, 0.77823, 1.6052),
        (58.8537, 0.01829, None),
        (8.478, 0.71456, 1.73234),  # 10
        (19.3234, d11, None),
        (27.8681, 0.08537, 1.88815),
        (1.9627, 0.72265, None),
        (-15.0271, 0.80385, 1.81264),
        (-1.845, 0.08537, 1.75844),  # 15
        (3.743, 0.08325, None),
        (2.8552, 0.6843, 1.60718),
        (-4.8336, 0.1069, None),
        (-3.0309, 0.08537, 1.83945),
        (-16.4257, d20, None),  # 20
        (-3.4527, 0.08537, 1.74678),
        (5.7, 0.34146, 1.85504),
        (-321.3362, d23, None),
        (0.0, 0.15854, None),
        (43.9054, 0.53392, 1.66152),  # 25
        (-4.255, 0.01829, None),
        (11.3523, 0.26799, 1.51825),
        (-454.6526, 0.01829, None),
        (10.9151, 0.73123, 1.51825),
        (-3.9122, 0.21951, 1.83932),  # 30
        (-25.7207, 4.29268, None),
        (6.1897, 0.71707, 1.51825),
        (-6.5219, 0.2032, None),
        (-9.4702, 0.21951, 1.83945),
        (3.5244, 0.76257, 1.51977),  # 35
        (-10.7857, 0.50836, None),
        (10.5784, 0.84487, 1.48915),
        (-3.72, 0.21951, 1.83932),
        (-17.4607, 0.02156, None),
        (6.3961, 0.59703, 1.52033),  # 40
        (-8.6239, 0.54878, None),
        (0.0, 3.65854, 1.60718),
        (0.0, 1.97561, 1.51825),
        (0.0, d44, None),  # 44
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
