"""Camera lens, 12 elements, 14.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.5235e-06, -9.7912e-10, 2.0882e-13, 2.6494e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (258.129, 5.0, 1.60311),  # 1
    (29.288, 22.654, None),
    (78.025, 2.5, 1.7725),
    (24.556, 12.425, None),
    (43.108, 7.0, 1.72151),  # 5
    (-78.363, 8.744, 1.62041),
    (0.0, 1.5, None),
    (0.0, 1.8, 1.51633),
    (0.0, 0.5, None),
    (24.566, 1.5, 1.7725),  # 10
    (13.65, 1.5, None),
    (18.165, 14.64, 1.48749),
    (-19.156, 3.0, None),
    (-18.533, 2.5, 1.62041),
    (15.852, 3.0, 1.72151),  # 15
    (-303.071, 1.0, None),
    (-33.465, 1.0, 1.92286),
    (29.201, 7.0, 1.48749),
    (-15.924, 0.1, None),
    (82.105, 5.8, 1.7725),  # 20
    (-35.13, 36.497, None),  # 21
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
