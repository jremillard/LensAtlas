"""Camera lens, 4 elements, 4.69 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (4.4604, -0.010893, 0.0079089),
    2: (-1435.0, -0.0029077, 0.0177),
    4: (0.063974, 0.018395, -0.0056187),
    5: (0.0, -0.01396, -0.0079821),
    6: (-0.83668, 0.16135, 0.00072167),
    7: (-0.98826, 0.044331, 0.0099636),
    8: (-8.4882, 0.0038781, -0.00055494),
    9: (-186170000000.0, 0.0097735, -0.0012384),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.16, 0.5, 1.5839),  # 1
    (-18.96, 0.05, None),
    (0.0, 0.05, None),
    (2.69, 1.15, 1.5891),
    (-5.73, 1.47, None),  # 5
    (-0.64, 0.5, 1.5839),
    (-1.09, 0.05, None),
    (2.85, 1.73, 1.5256),
    (96.57, 1.51, None),  # 9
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
