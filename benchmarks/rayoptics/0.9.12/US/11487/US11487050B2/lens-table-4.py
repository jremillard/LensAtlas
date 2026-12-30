"""Camera lens, 4 elements, 45.59 mm, f/13.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.61041e-06, 1.21044e-08, -3.5296e-12),
    4: (0.0, 2.17893e-06, -2.20791e-10, 0.0),
    6: (0.0, -1.56415e-06, 1.72159e-09, -2.99784e-12),
    9: (0.0, 6.74838e-07, -9.11601e-10, 6.34371e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (4627.206, 11.83, 1.5311),
    (-45.008, 1.0, None),
    (-102.526, 2.5, 1.64),
    (-500.0, 1.2, None),  # 5
    (122.504, 9.67, 1.5311),
    (-129.021, 1.0, None),
    (239.832, 17.55, 1.5311),
    (-72.37, 31.51, None),  # 9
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
