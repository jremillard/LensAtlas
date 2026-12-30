"""Camera lens, 10 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    15: (-1.0, -0.1645779),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5188, 0.08471, 1.713),  # 1
    (0.9116, 0.47714, None),
    (-3.1396, 0.49928, 1.717),
    (-2.1185, 0.1726, None),
    (0.8843, 0.0701, 1.788),  # 5
    (0.6547, 0.32675, None),
    (1.0664, 0.31445, 1.744),
    (-0.8614, 0.06994, 1.58),
    (12.362, 0.07663, None),
    (-6.894, 0.10818, 1.57),  # 10
    (-1.9554, 0.17054, None),
    (-0.9923, 0.22051, 1.733),
    (-1.0094, 0.05405, 1.823),
    (2.1121, 0.05038, None),
    (26.881, 0.10941, 1.788),  # 15
    (-1.2075, 0.00191, None),
    (-3.006, 0.10319, 1.788),
    (-1.061803, 1.3448, None),  # 18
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
