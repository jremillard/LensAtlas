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
    6: (0.001431, -3.6428e-06, 1.28349e-08, -4.91953e-10, 2.1378e-12),
    7: (-0.003178, 1.79e-06, -9.66198e-09, 1.98e-10, 2.9579e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.164, 7.074, 1.816),  # 1
    (109.122, 2.229, 1.84666),
    (35.275, 0.27, None),
    (13.354, 2.356, 1.84666),
    (9.923, 10.179, None),  # 5
    (-8.958, 1.95, 1.84666),
    (-11.563, 0.406, None),
    (-86.486, 2.308, 1.84666),
    (195.539, 5.657, 1.816),
    (-20.386, 28.381, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.006852767, None),  # 12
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
