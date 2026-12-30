"""Wafer-level camera lens, 6 layers. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.760089, 0.121872, 0.073816, 0.116174, 0.140321, 0.0, 0.0),
    3: (52.16469, -0.049867, 0.193086, -0.402285, 0.195662, 0.0, 0.0),
    5: (0.0, -0.536059, 0.246046, -3.222015, -7.360828, 64.9565, -150.003),
    7: (0.0, -0.065606, -0.048009, 0.059765, -0.047822, 0.017815, -0.002672),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.865061498, 0.243921129, 1.472),  # 1
    (0.0, 0.7, 1.516),
    (0.0, 0.110772828, 1.596),
    (4.237668711, 0.298735586, None),
    (-2.223361317, 0.15, 1.596),  # 5
    (0.0, 0.8, 1.516),
    (0.0, 0.38502141, 1.596),
    (11.70118589, 0.15, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.282353304, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
