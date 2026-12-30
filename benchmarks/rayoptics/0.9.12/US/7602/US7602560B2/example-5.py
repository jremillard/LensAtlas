"""Miniature camera lens, 3 elements, 2.8 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.0163, 0.34481, 0.98533, -7.3515, 28.87, -40.085),
    2: (2.4528, 0.15684, 0.3625, 0.19929, 5.4014, -0.21887),
    3: (-30.0, -0.22804, 0.35269, -0.96642, 0.99263, -0.23848),
    4: (-7.0103, -0.45404, 0.84922, -1.0562, 0.72172, -0.20321),
    5: (-9.7283, -0.28489, 0.14383, -0.0088897, -0.012119, 0.0023934),
    6: (-1.6155, -0.18936, 0.043371, -0.013456, 0.0045319, -0.00081127),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.895, 0.58, 1.58913),  # 1
    (1.408, 0.44, None),
    (8.464, 0.51, 1.80518),
    (2.637, 0.21, None),
    (1.559, 0.82, 1.58913),  # 5
    (2.377, 0.22, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.163981, None),  # 8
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
