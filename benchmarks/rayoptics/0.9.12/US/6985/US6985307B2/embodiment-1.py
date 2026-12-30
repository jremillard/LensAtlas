"""Camera lens, 3 elements, 3.656 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.03, -0.02, 0.036),
    2: (0.0, -0.026, 0.66, -2.0),
    5: (0.0, 0.014, -1.0, 2.65),
    6: (0.0, -0.1, -0.23, 0.23),
    7: (0.0, -0.28, -0.054, 0.033),
    8: (0.0, -0.15, 0.01, -0.003),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.34, 1.05, 1.525),  # 1
    (4.61, 0.06, None),
    (0.0, 0.05, None),
    (0.0, 0.21, None),
    (-1.35, 1.0, 1.525),  # 5
    (-1.54, 0.02, None),
    (2.95, 0.7994, 1.525),
    (2.17, 0.599, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.5, None),  # 10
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
