"""Camera lens, 12 elements, 85 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -4.02307e-07, -6.39223e-11, -4.11373e-14, -1.41683e-17, 1.44962e-20, 2.79592e-24, -2.72812e-27),
    4: (0.0, -4.02307e-07, -6.39223e-11, -4.11373e-14, -1.41683e-17, 1.44962e-20, 2.79592e-24, -2.72812e-27),
    19: (7.88575, 3.04672e-07, 3.32275e-10, -1.04662e-12, 1.27587e-15, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (121.371, 3.33, 1.84666),  # 1
    (222.042, 0.22, None),
    (69.664, 0.0, 2.31872),
    (69.664, 9.9, 1.497),
    (-77761.066, 0.15, None),  # 5
    (40.105, 12.21, 1.59522),
    (159.244, 0.0, None),
    (159.244, 2.89, 1.72047),
    (30.35, 6.08, None),
    (67.763, 6.76, 1.7725),  # 10
    (-692.244, 0.0, None),
    (-692.244, 3.65, 1.72047),
    (33.652, 8.02, None),
    (0.0, 7.85, None),
    (-35.775, 1.95, 1.6727),  # 15
    (63.478, 10.17, 1.881),
    (-50.818, 0.15, None),
    (247.394, 4.15, 1.854),
    (-137.022, 0.8, None),
    (257.38, 2.03, 1.71736),  # 20
    (74.361, 3.5, 1.881),
    (602.285, 39.694655, None),  # 22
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
