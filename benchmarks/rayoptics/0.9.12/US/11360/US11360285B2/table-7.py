"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.058  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.022057, -0.00332, 0.000293, -1.2e-05),
    4: (0.0, 0.021159, 0.007749, -0.00158, 0.000498),
    5: (0.0, -0.023916, 0.004073, -0.002305, 0.000397),
    6: (0.0, -0.001319, 0.000823, 0.0, 0.0),
    10: (0.0, -0.005284, -0.01539, 0.002147, -0.00012),
    11: (0.0, -0.023519, 0.005969, -0.001652, 8.6e-05),
    12: (0.0, -0.062308, 0.016333, -0.002216, 0.0),
    13: (0.0, -0.017908, -0.000703, 0.000752, -6.3e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.605, 0.853, 1.7725),  # 1
    (2.874, 1.661, None),
    (-16.267, 0.424, 1.5348),
    (1.914, 1.271, None),
    (-8.071, 2.2, 1.6142),  # 5
    (-2.897, 1.1, None),
    (0.0, 0.458, None),
    (3.808, 1.31, 1.5286),
    (-2.686, 0.202, None),
    (-5.319, 0.4, 1.6612),  # 10
    (3.092, 0.158, None),
    (2.786, 1.363, 1.5348),
    (-3.492, 0.1, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.102, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
