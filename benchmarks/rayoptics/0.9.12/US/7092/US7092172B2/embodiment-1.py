"""Miniature camera lens, 4 elements, 4.6 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.075798, 0.0068323, 0.0070011, 0.0, 0.0),
    2: (16.269, -0.044165, -0.051535, -0.13163, -0.0046932),
    4: (-0.78922, -0.10535, -0.0046823, 0.046585, -0.99136),
    5: (-1.4014, -0.0005839, 0.018702, 0.0, 0.0),
    6: (16.053, 0.00013798, -0.025576, 0.016382, -0.0031037),
    7: (-4.9016, -0.0304, 0.0017725, 0.0, 0.0),
    8: (-3.5486e+19, 0.012022, -0.00070126, 0.0, 0.0),
    9: (-593180000.0, 0.0033798, -0.00073468, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.33, 0.98, 1.5091),  # 1
    (3.3, 0.12, None),
    (0.0, 0.53, None),
    (-0.9, 0.5, 1.5839),
    (-1.23, 0.05, None),  # 5
    (-10.36, 0.98, 1.5091),
    (-4.45, 0.05, None),
    (500.0, 2.64, 1.5091),
    (-9.84, 0.6, None),  # 9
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
