"""Miniature camera lens, 4 elements, 0.9906 mm, f/2.2004. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.8631669, 0.6436758, -159.6018, 8206.267, -240902.9, 3815874.0, -30582150.0, 96519550.0, 0.0, 0.0),
    3: (116.3816, -5.315387, 239.7679, -9011.746, 230941.8, -5724754.0, 115079100.0, -1019396000.0, 0.0, 0.0),
    5: (-14.22326, -24.55783, 176.0403, 7924.923, -355675.2, 6763793.0, -57774390.0, 45156040.0, 3016566000.0, -17142710000.0),
    6: (-3.900128, -20.61046, 454.1373, -7925.713, 87426.15, -563775.7, 2305535.0, -6075618.0, -8395059.0, 133277700.0),
    7: (-388.716, -3.063321, 22.798, -160.5901, 402.4252, -1022.838, 11371.47, 50014.61, -1233233.0, 3972734.0),
    8: (-11.016, -4.563956, 37.98765, -253.8782, 1006.696, -2139.985, 1678.984, -713.2659, 5324.76, -4700.86),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.755560397, 0.22, 1.535),
    (-3.24140231, -0.012, None),
    (0.0, 0.17, None),
    (-0.385118635, 0.269, 1.567),  # 5
    (-0.237712279, 0.027, None),
    (1.219426548, 0.141, 1.661),
    (0.363399746, 0.091, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.395, None),  # 10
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
