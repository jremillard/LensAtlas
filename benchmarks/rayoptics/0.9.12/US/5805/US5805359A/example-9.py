"""Camera lens, 8 elements, 28.25 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.6049e-05, -1.5919e-07, 2.0286e-10, -3.4506e-12),
    13: (1.8226, -7.4032e-05, 1.6831e-07, -1.9821e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (140.9251, 10.04, 1.48749),  # 1
    (19.3851, 3.175, None),
    (29.6952, 2.0, 1.741),
    (63.4375, 6.529, None),
    (63.0315, 4.28, 1.7725),  # 5
    (-15.6267, 0.8, 1.58215),
    (57.725, 1.372, None),
    (0.0, 1.475, None),
    (123.0481, 2.524, 1.62364),
    (16.4456, 4.405, 1.7725),  # 10
    (-19.3728, 2.2, 1.84666),
    (-31.8861, 11.576, None),
    (-23.4321, 3.073, 1.48749),
    (-961.46, 9.958927, None),  # 14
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
