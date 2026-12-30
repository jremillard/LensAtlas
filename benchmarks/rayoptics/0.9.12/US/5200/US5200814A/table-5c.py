"""Projection lens for a television tube, 82.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.2686, 1.1259281e-06, -2.5413804e-09, 8.2202431e-13, -7.7196306e-17),
    2: (4.9164934, -1.3574354e-06, -7.591547e-10, 3.8837835e-13, -6.4454178e-17),
    3: (21.13092, 1.2714318e-06, 7.8633122e-10, -1.4432715e-13, -1.1645212e-17),
    4: (-0.87876731, 6.5197048e-07, 6.4518405e-11, 1.2614812e-13, -4.7224879e-17),
    8: (-9829.5977, 9.3400439e-07, 1.349241e-10, 5.9239457e-13, -4.5415641e-16),
    9: (-14.516611, 1.9059871e-06, 2.5723243e-11, 1.2099115e-12, -5.7567451e-16),
    10: (0.36361086, -1.7202501e-06, 5.6167071e-10, -3.2185019e-13, 1.6191711e-16),
    13: (4.5813494, -2.3355796e-07, 1.18242e-10, -1.4486896e-14, 5.5873481e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (85.726, 8.874, 1.5889),  # 1
    (130.12, 19.715, None),
    (-279.36, 9.5, 1.49334),
    (-114.17, 0.5, None),
    (72.267, 28.5, 1.6228),  # 5
    (-75.0, 1.5, 1.62399),
    (688.79, 9.8227, None),
    (1341.8, 7.2957, 1.49334),
    (-203.97, 27.984, None),
    (-54.748, 3.3421, 1.49334),  # 10
    (-50.132, 12.0, 1.44464),
    (0.0, 13.4, 1.53983),
    (-341.28, 0.0, None),  # 13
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
