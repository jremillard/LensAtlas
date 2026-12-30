"""Camera lens, 7 elements, 24.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    3: (-0.7723, -3.6748e-05, -3.4508e-07, -5.0037e-11, -3.4626e-11, 0.0, 0.0, 0.0, 0.0),
    11: (0.88307, 9.9594e-05, -1.683e-07, 2.4692e-08, -4.8304e-10, 5.0103e-12, -7.8821e-15, -3.1039e-16, 2.24e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-39.623, 0.8, 1.6727),  # 1
    (15.353, 0.1, None),
    (13.473, 2.22, 1.85135),
    (-101.479, 0.1, None),
    (0.0, 4.2, None),  # 5
    (56.606, 3.05, 1.883),
    (-9.77, 0.8, 1.6398),
    (880.538, 4.98, None),
    (-15.02, 0.8, 1.64769),
    (18.672, 4.94, 1.8514),  # 10
    (-15.542, 0.8, None),
    (-14.554, 1.0, 1.6889),
    (-55.7805, 11.12, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.520817, None),  # 15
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
