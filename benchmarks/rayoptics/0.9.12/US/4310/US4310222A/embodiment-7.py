"""Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.07336e-05, 5.38038e-09, -1.98246e-11, 3.65339e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (42.889, 3.1, 1.6968),  # 1
    (26.161, 11.55, None),
    (61.567, 5.83, 1.493),
    (57.577, 0.15, None),
    (30.956, 1.7, 1.6968),  # 5
    (16.443, 5.75, None),
    (32.978, 1.3, 1.7725),
    (16.486, 5.95, None),
    (357.247, 1.5, 1.6968),
    (12.444, 10.4, 1.60342),  # 10
    (-55.993, 2.53, None),
    (0.0, 1.8, 1.51633),
    (0.0, 0.7, None),
    (49.441, 5.6, 1.51742),
    (-12.228, 1.5, 1.6968),  # 15
    (-14.588, 1.08, None),
    (-13.862, 0.9, 1.7725),
    (-25.881, 1.7, None),
    (136.4, 9.65, 1.68893),
    (-21.198, 1.9, 1.59551),  # 20
    (54.226, 0.69, None),
    (-160.011, 0.8, 1.92286),
    (28.566, 5.53, 1.48749),
    (-17.829, 0.1, None),
    (277.71, 2.63, 1.804),  # 25
    (-43.605, 36.1, None),  # 26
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
