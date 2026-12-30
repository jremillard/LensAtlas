"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.063935, -4.80398e-06, -1.37707e-08, 8.14848e-11, -3.20387e-12),
    8: (8.485037, -1.88648e-06, 1.4159e-08, -2.54793e-11, 6.45001e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.303, 7.106, 1.816),  # 1
    (122.733, 2.392, 1.80299),
    (39.214, 0.1, None),
    (16.083, 2.735, 1.847),
    (10.777, 10.107, None),  # 5
    (-9.982, 2.133, 1.847),
    (-13.304, 0.1, None),
    (-87.603, 1.724, 1.78277),
    (78.887, 5.146, 1.82981),
    (-20.508, 27.747, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.107964, None),  # 12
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
