"""Miniature camera lens, 7 elements, 4.065 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.08359, 0.011053, 0.0060047, -0.0018777, 0.0016003, 0.0019599, 0.00057286, -0.00097705),
    2: (-84.713, -0.0044455, 0.0018224, 0.0050208, -0.00094957, -0.0047216, -0.001305, 0.001527),
    3: (-23.656, -0.028018, -0.0071284, 0.0026912, -0.0037667, 0.0011296, -0.00021904, 0.00084268),
    4: (-4.0229, -0.0065252, -0.012712, -0.0010869, -0.0014324, 0.00047019, 0.00039746, 0.0041805),
    5: (16.383, -0.00675, -0.04219, -0.024444, 0.00031314, 0.0038525, -0.0059893, 0.0014913),
    6: (23.732, -0.0071542, -0.036143, -0.0053612, 0.0055801, 0.0041053, 0.00054795, -0.0024571),
    7: (7.5495, -0.062764, 0.011203, 0.0034762, -0.00034135, -0.0001867, 6.9992e-05, -2.3452e-05),
    8: (89.368, -0.063459, 0.001849, -0.00027993, -0.0010561, -0.00023173, 0.00017931, 0.00014989),
    9: (-77.696, -0.030765, 0.0018468, 0.0017306, -0.0012467, -0.00013578, 3.5246e-05, 1.1e-05),
    10: (-3.8261, -0.057223, 0.018554, -0.0001966, -0.00018741, -4.6606e-05, 3.1382e-06, -2.9339e-06),
    11: (2.8756, -0.012353, 0.00010155, 0.00010505, 9.4233e-06, 2.6515e-06, 6.4006e-07, -1.7202e-08),
    12: (-27.044, -0.011017, 0.00022877, 3.9649e-05, 3.3702e-06, -8.0932e-07, -2.1171e-08, 7.5742e-08),
    13: (0.13353, -0.00057568, 0.0024355, 1.6024e-05, -1.5242e-05, -7.9868e-07, 2.5649e-10, 4.8266e-09),
    14: (-8.2874, -0.020294, 0.0038081, -0.00046906, 1.9741e-05, 9.025e-07, -1.9494e-09, -6.8118e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.163, 0.571, 1.5438),  # 1
    (5.494, 0.068, None),
    (3.878, 0.392, 1.661),
    (3.06, 0.496, None),
    (-4.876, 0.209, 1.661),  # 5
    (-6.985, 0.034, None),
    (7.046, 0.49, 1.5438),
    (-264.433, 0.525, None),
    (-60.511, 0.876, 1.5438),
    (-1.113, 0.036, None),  # 10
    (-6.31, 0.358, 1.8727),
    (-7.628, 0.279, None),
    (-4.252, 0.311, 1.5438),
    (1.336, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.405, None),  # 16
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
