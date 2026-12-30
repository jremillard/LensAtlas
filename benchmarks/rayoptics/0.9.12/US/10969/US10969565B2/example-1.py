"""Dot projector lens, 4 lenses, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.2975, 0.4805, -0.83005, 1.7007, 1.3699, -7.8838, 0.0, 0.0),
    2: (0.0, 0.41027, 1.4452, -18.285, 149.13, -911.89, 2431.9, -2251.9),
    3: (0.0, -1.0845, 1.5981, -167.35, 2964.3, -34588.0, 156390.0, -28757.0),
    4: (-15.3262, 2.9957, -18.077, 223.44, -2864.0, 28388.0, -168520.0, 433260.0),
    5: (-60.0, -0.20589, 0.281, 10.381, -76.181, 281.53, -490.59, 325.76),
    6: (4.5927, 0.17615, -5.6099, 55.872, -284.63, 777.72, -1082.7, 622.31),
    7: (3.7862, 0.16034, -3.6484, 32.761, -158.11, 403.91, -521.48, 269.22),
    8: (-0.3875, -0.00021, -0.07851, 0.22691, -0.25163, -0.87662, 2.197, -1.4572),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.7924, 0.5878, 1.63),  # 1
    (4.0668, 0.4773, None),
    (-0.7131, 0.26, 1.63),
    (0.8912, 0.527, None),
    (-3.6367, 0.3856, 1.53),  # 5
    (-1.7447, 0.035, None),
    (-2.1148, 0.5573, 1.76),
    (-1.0671, -0.3465, None),
    (0.0, 0.0, None),  # 9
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
