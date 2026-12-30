"""Camera lens, 13 elements, 35.125 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 2.37003e-07, -3.06261e-09, 2.65152e-12, 1.65677e-14, 0.0),
    21: (0.0, 5.86403e-06, 7.29923e-10, -3.9428e-13, 2.0184e-14, 0.0),
    22: (0.0, -6.05274e-06, 1.74111e-08, -8.7853e-11, 4.1516e-13, -2.9703e-16),
    23: (0.0, -3.67037e-06, 1.99563e-08, -6.92536e-11, 2.7069e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (235.294, 3.2, 1.5168),  # 1
    (31.299, 26.88, None),
    (-26.967, 3.2, 1.8467),
    (28171.365, 10.46, 1.8348),
    (-35.435, 0.3, None),  # 5
    (90.815, 7.79, 1.9229),
    (-126.369, 0.3, None),
    (201.531, 2.45, 1.8042),
    (217.108, 0.3, None),
    (39.977, 9.9, 1.5928),  # 10
    (-111.591, 2.4, 1.8467),
    (105.778, 4.99, None),
    (0.0, 2.91, None),
    (47.654, 1.6, 1.8052),
    (25.495, 12.76, None),  # 15
    (37.301, 1.71, 1.7433),
    (50.867, 5.98, None),
    (-26.973, 1.3, 1.8052),
    (-77.233, 1.0, None),
    (230.304, 6.83, 1.7308),  # 20
    (-29.024, 3.44, None),
    (741.136, 4.71, 1.8074),
    (-55.339, 0.5, None),
    (-77.844, 1.6, 1.9229),
    (0.0, 23.51, None),  # 25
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
