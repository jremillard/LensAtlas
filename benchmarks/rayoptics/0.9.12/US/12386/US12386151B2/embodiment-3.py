"""Camera lens, 6 elements, 3.297 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (0.22721, 0.00030254, 5.838e-05, 2.8124e-05, -1.7774e-05, 6.2943e-06, -1.2315e-06, 1.3947e-07, -8.5164e-09, 2.2117e-10),
    6: (-32334.0, -5.0419e-05, 0.0046237, -0.0033653, 0.0017712, -0.00061309, 0.00013796, -1.925e-05, 1.5067e-06, -4.9996e-08),
    11: (-199.0, 0.00028531, 2.9846e-05, -6.9317e-05, 6.9444e-05, -3.582e-05, 1.0607e-05, -1.7195e-06, 1.4366e-07, -4.6473e-09),
    12: (-4.4643, -0.0017891, -0.00017342, 0.00041375, -0.00031371, 0.00013694, -3.6249e-05, 5.8008e-06, -5.1458e-07, 1.9593e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.268, 1.063, 1.6968),  # 1
    (3.731, 4.439, None),
    (-5.58, 4.0, 1.8348),
    (-12.298, 0.089, None),
    (4.485, 2.664, 1.6477),  # 5
    (-89.258, 0.534, None),
    (7.666, 1.075, 1.6204),
    (-6.39, 0.0, None),
    (-6.39, 0.5, 1.9525),
    (9.886, 0.331, None),  # 10
    (1183.644, 0.781, 1.8017),
    (-5.948, 1.6, None),
    (0.0, 0.4, 1.5168),
    (0.0, 4.418, None),  # 14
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
