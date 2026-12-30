"""Photographic lens, 8 elements, 3.8 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.795e-05, 1.0894e-07, -1.1285e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.469, 2.05, 1.7725),  # 1
    (8.717, 4.54, None),
    (41.163, 1.88, 1.83481),
    (9.288, 2.78, None),
    (-42.341, 1.13, 1.67003),  # 5
    (6.943, 6.04, 1.71736),
    (-24.852, 17.12, None),
    (96.974, 4.73, 1.6691),
    (-19.675, 0.1, None),
    (186.361, 1.0, 1.84666),  # 10
    (12.663, 7.96, 1.7725),
    (-32.233, 0.1, None),
    (38.205, 8.37, 1.60311),
    (-23.598, 5.0, None),
    (0.0, 6.0, 1.49782),  # 15
    (0.0, -0.0003518915, None),  # 16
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
