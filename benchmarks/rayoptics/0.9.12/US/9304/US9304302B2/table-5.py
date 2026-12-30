"""Miniature camera lens, 3 elements, 2.14 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0011, 1.83e-05, 4.38e-07),
    2: (-0.835, 0.012, 0.00053, -0.000214),
    3: (0.0, -0.00641, -0.00108, -0.000134),
    4: (0.0, -0.00564, -0.00075, 0.000332),
    6: (0.0, -0.00315, 0.0011, 0.000468),
    7: (-2.8, 0.00336, 0.000861, 0.000556),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.1, 1.0, 1.492),  # 1
    (1.405, 1.93, None),
    (5.6, 1.83, 1.583),
    (-34.0, 1.454, None),
    (0.0, 0.141, None),  # 5
    (3.9, 1.5, 1.532),
    (-3.04, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.76, None),
    (0.0, 1.22, 1.544),  # 10
    (0.0, 0.18, None),
    (0.0, 0.75, 1.517),
    (0.0, 1.195, None),  # 13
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
