"""Camera lens, 6 elements, 141.201 mm, f/4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    11: (0.0, 2.4534e-05, 3.7886e-06, 1.5472e-06, 4.3182e-07, -5.7912e-08, 2.0033e-09, 2.7239e-10, -1.1801e-11, -1.0822e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.2, 10.15, 1.7725),  # 1
    (99.31, 4.55, None),
    (-149.5, 2.45, 1.80518),
    (44.54, 6.91, None),
    (87.02, 10.96, 1.70154),  # 5
    (-61.93, 7.45, None),
    (339.45, 7.11, 1.5927),
    (-20.71, 2.45, 1.804),
    (-1866.87, 3.1, None),
    (0.0, 11.19, None),  # 10
    (-21.6, 2.45, 1.49171),
    (-33.69, 53.099, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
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
