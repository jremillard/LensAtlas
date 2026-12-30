"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (7.1381, 0.0040034, -0.014903, 0.0064131),
    5: (0.0, 0.0083982, -0.0038234, -0.0073744),
    6: (0.0, 0.081884, 0.016154, -0.011018),
    7: (-1.0079, 0.011127, 0.0096565, 0.0011138),
    8: (-1.5841, -0.043508, 0.0048152, -0.00021719),
    9: (-3.3708, -0.031495, 0.0023335, -8.7619e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.8364, 0.9028, 1.52542),
    (-8.3419, 0.3425, None),
    (-4.3919, 0.6, 1.58423),
    (18.5501, 0.5093, None),  # 5
    (-1.905, 0.7767, 1.52542),
    (-1.5007, 0.2, None),
    (1.9964, 0.909, 1.52542),
    (1.7159, 2.3097, None),  # 9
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
