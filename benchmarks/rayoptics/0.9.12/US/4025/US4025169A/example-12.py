"""Camera lens, 13 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    20: (-1.0, 0.11375238, -0.091802926),
    21: (-1.0, -0.044713009, -0.064523482),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.06439, 0.102379, 1.62299),  # 1
    (1.2375, 0.440991, None),
    (10.38196, 0.125732, 1.66846),
    (2.10356, 0.262269, None),
    (-9.76062, 0.201702, 1.74555),  # 5
    (-2.47073, 0.005522, None),
    (2.54629, 0.084891, 1.54834),
    (1.11281, 0.620145, None),
    (-1.18498, 0.10796, 1.65843),
    (-2.0736, 0.016611, None),  # 10
    (7.38277, 0.494227, 1.45818),
    (-1.4912, 0.003862, None),
    (1.7186, 0.524953, 1.744),
    (-8.7979, 0.042897, None),
    (2.5224, 0.164345, 1.5981),  # 15
    (2.42654, 0.345369, None),
    (-2.2615, 0.212701, 1.62109),
    (-1.87031, 0.067369, 1.80518),
    (0.99891, 0.280335, 1.62059),
    (7.52353, 0.141992, None),  # 20
    (-12.94667, 0.167916, 1.744),
    (-3.2119, 0.015969, None),
    (7.0216, 0.239763, 1.78742),
    (-1.72219, 1.3745, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
