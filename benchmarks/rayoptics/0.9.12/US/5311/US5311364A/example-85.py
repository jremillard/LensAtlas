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
    8: (1.699649, -3.52644e-07, 5.95386e-10, -1.52788e-12, 1.05899e-13),
    10: (-0.010017, 4.96471e-07, -1.89235e-09, -2.3471e-12, 3.64297e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.177, 7.05, 1.816),  # 1
    (109.628, 2.194, 1.84666),
    (35.145, 0.329, None),
    (13.236, 2.337, 1.84666),
    (9.863, 10.272, None),  # 5
    (-8.791, 1.923, 1.84666),
    (-11.287, 0.386, None),
    (-87.953, 2.284, 1.84666),
    (178.235, 5.628, 1.816),
    (-20.483, 27.223, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.173735, None),  # 12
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
