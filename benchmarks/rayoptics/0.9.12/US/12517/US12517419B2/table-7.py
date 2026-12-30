"""Camera lens, 3 elements, 19 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (12.825, -0.0003, -3e-05),
    5: (0.813, 0.0007, 0.0002),
    6: (2.284, 0.0006, 0.0002),
    7: (7.525, 0.0003, -8e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (5.513, 2.0, 1.498),
    (58.302, 0.5, None),
    (16.16, 0.737, 1.62),
    (6.717, 0.173, None),  # 5
    (8.479, 1.562, 1.677),
    (8.849, 1.0, None),
    (0.0, 2.5, 1.519),
    (0.0, 11.5, 1.519),
    (0.0, 3.0, 1.519),  # 10
    (0.0, 0.5, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.1, None),  # 13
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
