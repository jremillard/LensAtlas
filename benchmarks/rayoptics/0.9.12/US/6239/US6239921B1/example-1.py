"""Camera lens, 5 elements, 6 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0029534, -0.00014479, 5.1131e-06, 0.0, 0.0),
    4: (0.0, 0.0044462, 2.3604e-06, -1.6909e-06, 0.0, 0.0),
    9: (0.0, 0.00059406, 4.3131e-05, -3.6203e-06, 2.4261e-07, 0.0),
    10: (0.0, 0.0032149, -9.2707e-05, 5.675e-05, -7.5308e-06, 4.4164e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.667, 2.095, 1.84666),  # 1
    (7.636, 0.1, None),
    (5.781, 1.0, 1.5251),
    (2.44, 3.696, None),
    (0.0, 1.089, None),  # 5
    (-12.819, 0.75, 1.7985),
    (7.663, 3.435, 1.7725),
    (-5.75, 0.763, None),
    (5.439, 3.498, 1.5251),
    (30.968, 1.164, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 2.008891, None),  # 12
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
