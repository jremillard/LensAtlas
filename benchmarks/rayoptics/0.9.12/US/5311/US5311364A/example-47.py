"""Reproduction lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.144502, 3.62575e-07, 1.50066e-09, 1.99823e-10, -4.09608e-13),
    5: (0.048302, 1.05777e-05, 3.15461e-08, 1.12625e-10, -8.09483e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.221, 6.722, 1.72916),  # 1
    (81.984, 3.083, 1.78472),
    (42.237, 0.1, None),
    (17.517, 3.44, 1.84666),
    (11.326, 9.638, None),  # 5
    (-8.455, 2.519, 1.74077),
    (-11.193, 0.1, None),
    (-132.986, 1.0, 1.68893),
    (62.563, 5.543, 1.72916),
    (-20.507, 26.473, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.02369, None),  # 12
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
