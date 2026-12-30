"""Camera lens, 7 elements, 90 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 9.314e-06, 3.03e-09, 1.904e-12),
    6: (0.0, 1.01e-05, 3.806e-09, 2.835e-12),
    12: (0.0, 1.946e-06, -4.265e-11, -1.258e-13),
    13: (0.0, 2.324e-06, 9.915e-11, -1.519e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.4, 9.0, 1.78472),  # 1
    (1117.99, 0.5, None),
    (222.16, 5.0, 1.71299),
    (45.38, 70.0, None),
    (106.67, 3.0, 1.49171),  # 5
    (106.67, 55.0, None),
    (-98.34, 5.0, 1.78472),
    (431.72, 10.0, 1.7725),
    (-133.0, 0.5, None),
    (299.99, 17.0, 1.71299),  # 10
    (-90.72, 0.5, None),
    (734.12, 5.0, 1.47171),
    (734.12, 183.287044, None),  # 13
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
