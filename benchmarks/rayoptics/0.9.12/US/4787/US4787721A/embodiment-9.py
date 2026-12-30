"""Camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.7446e-06, 1.7177e-09, -8.5908e-12, 1.3103e-14, -7.3939e-18),
    9: (0.0, 1.5781e-07, 3.9918e-09, 1.2694e-11, -5.1672e-14, 7.3965e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (39.834, 10.99, 1.60311),  # 1
    (84.827, 3.88, None),
    (164.897, 4.49, 1.4914),
    (106.272, 4.49, None),
    (-163.359, 4.49, 1.84666),  # 5
    (149.525, 3.99, None),
    (78.408, 13.16, 1.7725),
    (-80.748, 29.68, None),
    (-25.864, 3.82, 1.4914),
    (-100.347, 0.5, None),  # 10
    (-200.546, 7.04, 1.781),
    (-100.581, 27.55397, None),  # 12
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
