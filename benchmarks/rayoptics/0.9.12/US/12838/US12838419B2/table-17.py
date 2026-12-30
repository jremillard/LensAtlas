"""Miniature camera lens, 3 elements, 4 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    3: (14.9, -0.10045, 0.80964, -12.699, 114.83, -679.22, 2771.7, -8046.6, 16890.0, -25713.0, 28108.0, -21481.0, 10883.0, -3280.0, 444.0),
    4: (-2.6545, -0.68164, 2.8433, -8.6631, 17.87, -22.736, 10.333, 20.897, -50.794, 56.729, -39.476, 17.933, -5.1882, 0.87, -0.0644),
    5: (-30.193, -1.0901, 3.1909, -7.0179, 11.44, -13.683, 12.049, -7.8215, 3.7271, -1.2867, 0.31343, -0.051287, 0.0051285, -0.000252, 2.54e-06),
    6: (-9.1851, -0.34749, 0.6834, -1.0587, 1.2679, -1.1838, 0.87583, -0.51442, 0.23615, -0.082458, 0.021167, -0.0038268, 0.00045752, -3.23e-05, 1.01e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.442, 1.776, 1.713),  # 1
    (5.319, 0.82, None),
    (-4.639, 1.303, 1.6613),
    (-1.508, 0.14, None),
    (2.138, 0.348, 1.6613),  # 5
    (1.072, 0.752, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.05, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.045, None),  # 10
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
