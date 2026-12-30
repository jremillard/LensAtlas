"""Camera lens, 3 elements, 1 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.434, -0.487, 9.42, -56.6, 1020.0),
    2: (9.98, 2.56, -41.9, 3799.0, 234200.0),
    4: (0.398, 5.362, -721.0, 82900.0, -2470000.0),
    5: (-0.2502, 7.99, 13.19, 67.34, 2543.0),
    6: (26.64, -0.004317, 2.109, 11.9, -41.0),
    7: (-63.1, -4.17, 17.55, -44.6, 140.1),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.353, 0.299, 1.525),  # 1
    (0.611, 0.0263, None),
    (0.0, 0.0646, None),
    (-0.302, 0.278, 1.525),
    (-0.268, 0.0421, None),  # 5
    (2.763, 0.2106, 1.525),
    (1.127, 0.2703, None),
    (0.0, 0.125, 1.5),
    (0.0, 0.1, None),  # 9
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
