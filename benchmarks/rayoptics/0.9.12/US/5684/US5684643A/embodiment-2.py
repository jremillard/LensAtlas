"""Camera lens, 8 elements, 4.05 mm, f/0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -3.6676e-05, 2.1269e-07, -8.294e-11, -4.3867e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.654, 1.3, 1.7432),  # 1
    (12.212, 6.3, None),
    (-138.233, 1.2, 1.6968),
    (21.395, 4.36, None),
    (71.089, 4.18, 1.84666),  # 5
    (-22.431, 3.87, None),
    (13.561, 2.5, 1.84666),
    (7.058, 6.66, None),
    (0.0, 9.11, None),
    (-91.388, 4.25, 1.788),  # 10
    (-16.007, 0.1, None),
    (44.135, 1.2, 1.84666),
    (10.068, 8.12, 1.7725),
    (-54.315, 0.1, None),
    (14.481, 5.12, 1.66625),  # 15
    (-186.107, 3.68, None),
    (0.0, 5.7, 1.49782),
    (0.0, 0.002404635, None),  # 18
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
