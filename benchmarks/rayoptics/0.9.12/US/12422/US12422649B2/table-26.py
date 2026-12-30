"""Camera lens, 5 elements, 14.018 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.3387, 0.00011188, -2.5878e-05, 6.6601e-07, -1.9024e-08, 2.9249e-10),
    2: (-0.4497, -0.00072148, -9.4785e-06, 2.4955e-07, -1.0095e-08, 2.2587e-10),
    4: (-0.0386, -8.9677e-05, 2.144e-07, -1.8017e-08, 6.869e-10, -5.078e-12),
    5: (-1.261, 0.00016358, 4.7916e-08, -1.2747e-08, 7.1537e-10, -5.9593e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.1342, 1.9323, 1.55),  # 1
    (8.5121, 1.9601, None),
    (0.0, 4.5332, None),
    (10.7852, 4.4772, 1.63),
    (-14.3149, 0.1, None),  # 5
    (28.992, 3.1828, 1.62),
    (-12.0265, 2.0968, 1.67),
    (6.2599, 0.8561, None),
    (8.6319, 4.5779, 1.84),
    (10.0612, 1.0, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 1.8764, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.125, None),  # 14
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
