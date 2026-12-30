"""Miniature camera lens, 3 elements, 4.27 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1912, 0.010754, -0.053431, 0.26513, -0.64481, 0.90158, -0.6531, 0.19753, 0.0, 0.0),
    2: (8.0385, 0.0036844, -2.8255e-05, -0.056475, 0.17004, -0.23734, 0.11978, -0.0083061, 0.0, 0.0),
    4: (-65.162, -0.22816, -2.324, 36.583, -359.51, 2156.3, -8104.2, 18472.0, -23307.0, 12441.0),
    5: (-8.91, 0.10828, 0.82726, -11.992, 98.413, -495.26, 1558.9, -2999.0, 3228.5, -1491.4),
    6: (-99.0, -0.36045, 0.94189, -2.3712, 4.6287, -6.05, 5.0582, -2.5606, 0.70858, -0.081904),
    7: (-99.0, -0.24676, 0.56355, -2.0539, 4.9716, -7.9696, 8.2582, -5.3014, 1.9039, -0.29015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0763, 0.7086, 1.528),  # 1
    (3.527, 0.2267, None),
    (0.0, 0.6224, None),
    (-3.6803, 0.24, 1.622),
    (6.7417, 0.636, None),  # 5
    (-3.7348, 0.3489, 1.528),
    (-12.3958, 0.3373, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.4057, None),  # 9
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
