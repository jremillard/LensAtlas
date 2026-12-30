"""Camera lens, 9 elements, 36 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 8.51e-07, -4.688e-09, -3.171e-12),
    17: (0.0, 3.741e-06, 4.418e-09, 3.717e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.778, 2.4, 1.7725),  # 1
    (25.452, 10.698, None),
    (163.71, 2.4, 1.804),
    (26.571, 0.2, 1.53256),
    (22.112, 12.719, None),  # 5
    (66.269, 7.388, 1.80518),
    (199.085, 4.362, None),
    (47.927, 15.0, 1.51742),
    (-54.997, 8.627, None),
    (38.717, 7.201, 1.48749),  # 10
    (-34.813, 1.501, 1.801),
    (-567.66, 4.462, None),
    (0.0, 8.849, None),
    (69.873, 1.5, 1.80518),
    (33.942, 1.231, None),  # 15
    (115.692, 4.462, 1.58636),
    (-47.652, 58.0, None),  # 17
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
