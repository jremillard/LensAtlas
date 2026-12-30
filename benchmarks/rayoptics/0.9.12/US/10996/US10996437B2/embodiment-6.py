"""Miniature camera lens, 5 elements, 3.45 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.6382, 0.0096667, 0.13399, -0.85878, 2.8695, -6.2784, 8.8198, -7.6908, 3.7836, -0.80336),
    2: (-99.0, -0.13662, 0.58345, -2.0169, 5.5202, -11.732, 17.529, -16.908, 9.3565, -2.249),
    3: (14.9231, -0.18075, 0.71579, -1.8929, 4.1002, -6.8237, 7.9187, -5.8341, 2.3999, -0.43491),
    4: (0.5539, -0.10725, 0.11699, 1.4671, -10.733, 39.86, -88.699, 118.25, -86.871, 27.11),
    5: (60.9123, -0.17062, 0.5567, -4.6234, 23.261, -73.378, 144.26, -171.54, 112.49, -30.814),
    6: (13.6154, -0.062493, -0.38409, 1.9659, -6.9365, 15.245, -21.217, 18.171, -8.766, 1.8382),
    7: (20.8412, 0.025082, -0.1048, 0.11202, -0.32463, 0.64798, -0.7311, 0.45408, -0.14385, 0.018304),
    8: (-4.3042, -0.0076371, -0.29718, 0.7058, -0.96542, 0.82561, -0.42635, 0.12889, -0.021065, 0.0014416),
    9: (40.6073, -0.24703, 0.063315, 0.029144, -0.01604, 0.0014998, 0.00065379, -0.00021227, 2.5171e-05, -1.1372e-06),
    10: (-6.2152, -0.14454, 0.07772, -0.030232, 0.0075369, -0.001163, 8.9277e-05, -6.4083e-07, -1.1763e-07, -1.3264e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8628, 0.5741, 1.546),  # 1
    (-19.9566, 0.0585, None),
    (4.5164, 0.3, 1.666),
    (1.9787, 0.2594, None),
    (12.0381, 0.4766, 1.546),  # 5
    (-13.8626, 0.414, None),
    (-6.6636, 0.7409, 1.536),
    (-0.8466, 0.0556, None),
    (40.4575, 0.4162, 1.546),
    (0.8062, 0.368, None),  # 10
    (0.0, 0.2069, 1.517),
    (0.0, 0.6298, None),  # 12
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
