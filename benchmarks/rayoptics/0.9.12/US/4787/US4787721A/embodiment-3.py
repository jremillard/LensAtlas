"""Camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -8.7983e-07, 1.83e-10, 1.0957e-12, -6.6739e-16, 7.8273e-20),
    11: (0.0, 7.3632e-07, -5.901e-09, 3.0835e-11, -6.1675e-14, 6.6071e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (39.635, 13.58, 1.7425),  # 1
    (140.441, 3.93, None),
    (-179.613, 4.53, 1.75),
    (80.764, 6.45, None),
    (201.831, 4.43, 1.4914),  # 5
    (316.285, 3.05, None),
    (103.482, 8.07, 1.717),
    (-105.78, 16.64, None),
    (-32.981, 4.03, 1.4914),
    (-44.97, 6.54, None),  # 10
    (-25.868, 4.53, 1.4914),
    (-35.312, 32.51751, None),  # 12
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
