"""Miniature camera lens, 4 elements, 1.9 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-82.7705, 3.08728, -37.8722, 312.392, -1635.7, 4653.2, -5542.56),
    3: (14.874, -0.447437, -4.49341, 38.8552, -220.044, 618.958, -687.038),
    4: (-68.3118, -1.25761, 0.350916, -20.6444, 117.68, -166.358, 31.9018),
    5: (76.5203, -0.75898, 2.14399, -14.1033, 42.3696, -43.5033, 8.24935),
    6: (-18.9847, -1.03248, 7.42482, -30.1873, 70.3425, -79.2031, 32.2034),
    7: (-0.854267, 1.04452, -3.09791, 7.76739, -7.9101, 4.51131, -1.47454),
    8: (-3.17657, -0.724543, 1.0723, -1.1406, 0.744156, -0.252285, 0.0342815),
    9: (-4.56623, -0.367673, 0.429899, -0.39014, 0.213154, -0.0643494, 0.0081765),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.057767448, None),  # 1
    (1.34373826578, 0.34359251, 1.5445),
    (-18.5268840875, 0.254816964, None),
    (-7.51814914845, 0.224241029, 1.6713),
    (6.56282360258, 0.116764115, None),  # 5
    (-1.07494190146, 0.457682398, 1.5445),
    (-0.51393955155, 0.018923181, None),
    (1.14357944078, 0.352527336, 1.5445),
    (0.503527692812, 0.638255686, None),
    (0.0, 0.145, 1.518),  # 10
    (0.0, 0.211589564, None),  # 11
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
