"""Miniature camera lens, 3 elements, 4.057 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.7782, 0.0061057, 0.0014542, -0.00049868, 0.00016539),
    2: (15.0, 0.006122, -0.00075168, 0.0015948, -1.7231e-05),
    4: (-0.15567, 0.0061538, -0.21453, 0.30585, -0.20991),
    5: (-0.63493, -0.044642, 0.012082, 0.0088202, -0.0056296),
    6: (-3.0, -0.14745, 0.032555, 0.0043398, -0.002272),
    7: (-2.9045, -0.097978, 0.023732, -0.0025696, -4.0956e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.887, 1.137, 1.53048),  # 1
    (50.974, 0.745, None),
    (0.0, 0.5, None),
    (-3.04, 1.696, 1.53048),
    (-1.374, 0.1, None),  # 5
    (1.971, 0.7, 1.5834),
    (1.157, 1.0, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.6779026, None),  # 9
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
