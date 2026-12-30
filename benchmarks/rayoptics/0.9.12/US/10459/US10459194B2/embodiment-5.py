"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.73231, -0.028178, 0.08683, 0.012417, -0.11679, 0.0, 0.0),
    4: (-313.67, 0.40302, -0.034625, -1.0493, 0.84764, 0.0, 0.0),
    5: (4.8351, 0.70662, -0.09147, 0.95686, -4.9062, 8.4796, -3.5847),
    6: (-1.7929, 0.38759, 0.87775, 3.4398, -5.5696, 27.203, -242.78),
    7: (-13.315, -2.702, 9.8176, -19.463, -1217.4, 12145.0, -42901.0),
    8: (-24.165, 7.1283, -58.923, 607.52, -4447.2, 15956.0, -23773.0),
    9: (207.44, 0.43902, -1.2085, 6.9948, -15.207, 11.01, 3.3157),
    10: (0.14062, 0.079338, 0.78301, -3.6234, 16.465, -31.451, 28.647),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.19, None),  # 1
    (0.0, -0.19, None),
    (1.124, 0.612, 1.6809),
    (-6.653, 0.03, None),
    (1.829, 0.34, 1.6112),  # 5
    (0.872, 0.519, None),
    (-0.766, 0.242, 1.6112),
    (0.849, 0.507, None),
    (-9.601, 0.589, 1.6112),
    (-0.799, 0.5, None),  # 10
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
