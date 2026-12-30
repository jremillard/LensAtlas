"""Camera lens, 10 elements, 5.5 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.6612e-05, -4.6602e-08, 4.186e-11, 1.4065e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.122, 2.0, 1.72),  # 1
    (15.0209, 8.48, None),
    (724.102, 2.94, 1.80518),
    (-57.173, 0.15, None),
    (23.509, 0.81, 1.72),  # 5
    (8.0181, 5.0, None),
    (86.903, 16.0, 1.80518),
    (-19.292, 0.5, None),
    (-13.368, 1.0, 1.62041),
    (-16.674, 0.61, None),  # 10
    (-10.9555, 1.0, 1.62041),
    (-13.595, 1.04, None),
    (72.221, 5.62, 1.7725),
    (-16.881, 2.2, 1.84666),
    (18.337, 0.71, None),  # 15
    (53.719, 3.88, 1.64),
    (-14.766, 0.15, None),
    (19.712, 2.15, 1.6516),
    (-35.597, 14.97, None),  # 19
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
