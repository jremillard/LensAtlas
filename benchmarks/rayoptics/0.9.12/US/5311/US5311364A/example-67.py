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
    3: (0.244687, 8.5863e-07, -6.74626e-09, -4.41147e-11, 7.1805e-13),
    8: (3.636485, -7.4776e-07, 5.39439e-09, 7.69728e-12, 1.178e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.272, 7.169, 1.816),  # 1
    (106.754, 2.389, 1.84666),
    (36.422, 0.302, None),
    (13.763, 2.346, 1.84666),
    (10.051, 10.028, None),  # 5
    (-8.947, 2.006, 1.84666),
    (-11.554, 0.223, None),
    (-92.732, 2.287, 1.84666),
    (165.714, 5.59, 1.816),
    (-20.605, 28.572, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 0.007251285, None),  # 12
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
