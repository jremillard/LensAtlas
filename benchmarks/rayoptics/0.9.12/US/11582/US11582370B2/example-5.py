"""Zoom lens, 14 elements, 12.468 to 57.7825 mm, f/2.92725 to 4.14033. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.62  # no value depends on it

POSITIONS = {  # d3, d11, d21, d23, d25, d29
    1: (0.5, 31.8886, 3.0172, 3.5057, 2.4622, 1.0002),
    2: (15.3503, 10.7749, 5.5567, 5.2825, 7.1401, 1.04282),
    3: (37.7357, 1.6792, 5.0638, 6.6779, 18.084, 0.98032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 9.03227e-05, 2.37974e-07, -9.40223e-09, 1.5985e-10, -1.1771e-12, 3.76057e-15),
    7: (0.0, 6.4141e-05, -1.45091e-07, -5.10014e-10, 8.20552e-12, 0.0, -5.36079e-15),
    13: (0.0, 2.00288e-05, 1.02099e-07, 5.54625e-09, -1.03623e-10, 1.28036e-12, -5.36079e-15),
    14: (0.0, 6.33712e-05, 2.70325e-07, 2.753e-09, -1.47997e-11, 1.73066e-13, 1.74151e-16),
    20: (4.53865, -5.87475e-05, -7.42444e-07, 8.8664e-09, -1.293e-10, -1.91561e-13, 0.0),
    21: (0.0, -3.23199e-05, -7.64616e-07, 1.41535e-08, -2.05627e-10, 3.91779e-13, 0.0),
    22: (0.0, 0.000195149, -4.77097e-06, 7.13337e-08, -5.05341e-10, 0.0, 0.0),
    23: (0.0, 0.000204564, -4.76772e-06, 6.63174e-08, -4.66752e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d21, d23, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (54.681, 1.5, 1.76182),  # 1
        (32.8214, 9.366, 1.63658),
        (580.3684, d3, None),
        (105.0837, 0.9, 1.76416),
        (12.1844, 5.702, None),  # 5
        (178.0312, 2.0, 1.58699),
        (72.7839, 6.0145, None),
        (-15.7972, 0.75, 1.5501),
        (-38.3662, 0.2, None),
        (246.3964, 1.9835, 1.92501),  # 10
        (-70.2451, d11, None),
        (0.0, 0.8208, None),
        (17.2022, 2.7374, 1.6859),
        (79.2588, 3.1314, None),
        (33.4624, 4.2, 1.57668),  # 15
        (-22.4072, 0.5, None),
        (-33.1665, 0.7, 1.99659),
        (14.3571, 5.0937, 1.497),
        (-26.3894, 0.4, None),
        (31.8894, 3.1, 1.56798),  # 20
        (-46.7096, d21, None),
        (550.0453, 1.0, 1.64062),
        (18.6081, d23, None),
        (24.7562, 1.7799, 1.60713),
        (73.4898, d25, None),  # 25
        (-40.5108, 1.5, 1.72916),
        (-82.7772, 11.7, None),
        (0.0, 4.2, 1.5168),
        (0.0, d29, None),  # 29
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
