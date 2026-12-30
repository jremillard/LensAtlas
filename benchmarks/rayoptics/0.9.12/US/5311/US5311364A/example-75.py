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
    7: (-0.037968, 9.25355e-06, -1.74783e-08, 6.62639e-10, -8.97527e-12),
    10: (-0.007783, 4.07081e-07, -3.64396e-09, 6.1632e-11, 1.1753e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.066, 6.798, 1.816),  # 1
    (143.122, 1.952, 1.83028),
    (38.755, 0.1, None),
    (13.442, 2.694, 1.847),
    (9.829, 10.377, None),  # 5
    (-10.769, 2.45, 1.847),
    (-15.223, 0.1, None),
    (-99.397, 2.477, 1.78691),
    (102.561, 5.712, 1.81977),
    (-20.143, 28.41, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.105385, None),  # 12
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
