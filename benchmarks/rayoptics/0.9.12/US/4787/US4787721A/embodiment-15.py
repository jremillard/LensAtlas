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
    7: (0.0, -3.3701e-06, 2.1986e-10, 1.5898e-12, -1.9714e-15, -6.4675e-20),
    9: (0.0, 3.2305e-06, -9.5353e-09, 3.9815e-11, -5.156e-14, 7.3964e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.002, 11.55, 1.713),  # 1
    (73.989, 7.35, None),
    (-112.095, 4.47, 1.84666),
    (297.669, 8.0, None),
    (56.236, 11.01, 1.6968),  # 5
    (-99.544, 0.5, None),
    (-880.033, 5.03, 1.4914),
    (170.388, 25.55, None),
    (-24.063, 3.82, 1.4914),
    (-75.136, 0.5, None),  # 10
    (-220.365, 7.04, 1.7725),
    (-100.639, 26.51965, None),  # 12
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
