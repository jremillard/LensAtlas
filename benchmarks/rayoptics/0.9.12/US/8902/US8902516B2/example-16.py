"""Miniature camera lens, 6 elements, 1.31 mm, f/2.0. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.036657033, -0.0011693465, -0.0010696269, -0.00021402853, -1.8362935e-05, 3.7072483e-06, 2.2919507e-06, 7.3540686e-07, 1.6082904e-07, 1.7840356e-08, -5.7442838e-09, -3.7072607e-09, -1.2231102e-09, -2.0449764e-10, 1.9397425e-11, 4.0633566e-11, 6.3533702e-12, -2.5429409e-12),
    4: (-1.0, 0.038072568, -0.023112886, 0.017887996, 0.0071533657, -0.00034055181, -0.0011962724, -0.00060106857, -0.00019787773, -3.4109616e-05, 1.0485822e-05, 1.3957976e-05, 8.252563e-08, 3.2415168e-06, 7.0349302e-07, -1.946756e-07, -2.9079628e-07, -1.402174e-07, 4.1144932e-08),
    5: (-1.0, -0.011974054, 0.015962746, 0.0024764019, 0.0015499029, 0.00046728857, -0.00031431346, -0.0002666233, -5.6285323e-05, 2.9468305e-05, 2.2993164e-05, 6.3077195e-08, -1.2538044e-06, -2.2344046e-06, -1.1657029e-06, -7.9426355e-08, 2.6701232e-07, 2.1639629e-07, -8.3019456e-08),
    6: (-1.0, -0.0024909692, 0.020610524, -0.0045992208, -0.015270179, 0.017786778, 0.019760912, -0.0040411666, -0.02188525, -0.017431835, 0.014852625, -0.016813019, 0.085484969, -0.073322171, -0.033300632, 0.11977025, -0.11097353, 0.040617885, -0.0028915634),
    10: (0.0, -0.0080725986, -0.011831671, 0.00081539058, 0.00020518478, -0.00018443362, -8.3541204e-05, 2.4485575e-05, 3.8479657e-05, 9.7995834e-06, -1.909166e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, -0.014837526, -0.0018995953, -0.00077828305, 1.4135008e-05, 5.7851345e-05, 1.4053162e-05, -2.164886e-06, -2.1189145e-06, -9.2687142e-07, -5.9359664e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-1.0, 0.0082105919, -0.0079168456, 0.00037999098, 0.00031885879, 5.7961484e-05, 4.7033433e-06, 2.052679e-07, 2.1351975e-07, 6.7858798e-09, -1.1509747e-07, -1.4222116e-07, -7.426997e-08, -2.1355037e-08, 1.8946094e-09, 7.9489272e-09, 3.7856274e-09, -4.2847331e-10, -4.6756867e-10),
    13: (-1.0, 0.0089302603, 0.015224564, -0.0028235937, -0.00093350545, 3.3434863e-05, 0.00010792124, 3.7305926e-05, 6.5004409e-06, -1.6080304e-06, -1.4532413e-06, -5.3485351e-07, -5.6687041e-08, 6.2037917e-08, 5.9265913e-08, -2.3314872e-08, 9.957695e-09, -5.7677101e-09, 1.0174086e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.7533, 1.1, 1.7725),  # 1
    (4.3303, 2.57437, None),
    (-6.0784, 1.10069, 1.5339),
    (1.8968, 1.00457, None),
    (2.8661, 2.86877, 1.6336),  # 5
    (18.5046, 0.26287, None),
    (0.0, 0.3002, None),
    (5.4023, 2.61305, 1.618),
    (-2.8661, 0.2, None),
    (-11.1783, 0.8, 1.6336),  # 10
    (3.6728, 0.15, None),
    (4.1487, 2.37759, 1.5339),
    (-2.2022, 1.45, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.59871, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
