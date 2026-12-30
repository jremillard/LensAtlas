"""Wide-angle lens, 3 elements, 0.42 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.021  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-96.3042, 0.01271, 4.6288, -41.264, 166.2, -330.66, 264.18),
    2: (-0.958655, 5.4523, -94.771, 4818.8, -69616.0, 427310.0, 0.0),
    4: (-0.958098, -3.0031, 136.82, -5934.5, 126320.0, -1196000.0, 0.0),
    5: (-0.790378, 18.239, -339.65, 6796.2, -128000.0, 1418600.0, -7298600.0),
    6: (-1.68259, 28.64, -1091.2, 26059.0, -526870.0, 6387600.0, -39565000.0),
    7: (-99.0, 10.47, -160.71, 1539.6, -10780.0, 52523.0, -123340.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.8213, 0.143, 1.534),  # 1
    (0.3323, 0.461, None),
    (0.0, 0.067, None),
    (0.3699, 0.336, 1.544),
    (-0.2527, 0.11, None),  # 5
    (-0.2998, 0.268, 1.697),
    (-1.4846, 0.15, None),
    (0.0, 0.1, 1.517),
    (0.0, 0.1391, None),  # 9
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
