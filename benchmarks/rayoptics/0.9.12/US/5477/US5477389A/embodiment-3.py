"""Wide-angle lens, 8 elements, 3.8 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00017567, -2.7089e-07, 2.3902e-09, -4.5358e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.228, 2.0, 1.7725),  # 1
    (8.908, 4.58, None),
    (40.882, 1.81, 1.83481),
    (9.658, 3.06, None),
    (-28.84, 1.11, 1.7859),  # 5
    (11.789, 6.85, 1.84666),
    (-25.73, 15.0, None),
    (-48.379, 5.15, 1.6691),
    (-12.528, 0.1, None),
    (98.265, 1.5, 1.84666),  # 10
    (11.475, 8.9, 1.6968),
    (-32.134, 3.24, None),
    (72.065, 4.81, 1.804),
    (-22.404, 5.84, None),
    (0.0, 6.0, 1.49782),  # 15
    (0.0, 0.001101, None),  # 16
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
