"""Camera lens, 4 elements, 3.8 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.49333, -0.00044769, 0.0002408, -3.9695e-06, -1.0249e-06, 8.5239e-08),
    7: (-2.3478, 0.00043552, -4.0643e-05, 1.2147e-05, -1.1113e-06, 1.1718e-07),
    9: (-8.0636, -0.00088747, 9.9794e-05, -3.3162e-05, 5.035e-06, -2.6375e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.563, 1.17, 1.492),  # 1
    (3.343, 10.86, None),
    (0.0, 1.0, 1.492),
    (0.0, 3.6, None),
    (15.085, 1.5, 1.72916),  # 5
    (-11.553, 1.0, None),
    (9.247, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (66.208, 1.0, None),
    (0.0, 2.8, 1.51633),  # 10
    (0.0, 3.86852, None),  # 11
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
