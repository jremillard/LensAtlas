"""Camera lens, 6 elements, 5.5 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0032598, -0.00053772, 4.0558e-05, -1.1829e-06),
    2: (0.0, 0.00023068, -0.00087711, -3.2225e-05, 0.0),
    6: (0.0, 0.00018957, 7.57251e-05, 1.5634e-05, 0.0),
    7: (0.0, 0.0033291, 9.1104e-05, 1.9074e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14.466, 1.0, 1.5251),  # 1
    (2.869, 2.022, None),
    (8.079, 1.951, 1.7725),
    (-9.79, 2.694, None),
    (0.0, 1.703, None),  # 5
    (-27.83, 1.99, 1.5251),
    (-4.334, 0.167, None),
    (-7.673, 0.75, 1.75),
    (9.263, 3.916, 1.7725),
    (-7.281, 1.72, None),  # 10
    (0.0, 3.4, 1.5168),
    (0.0, 2.686695, None),  # 12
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
