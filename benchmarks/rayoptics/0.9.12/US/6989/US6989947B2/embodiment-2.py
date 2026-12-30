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
    1: (0.409, -0.585, 11.23, -60.7, 865.2),
    2: (9.71, 2.65, -152.9, -376.0, 562000.0),
    4: (0.394, 5.911, -841.1, 82000.0, -2550000.0),
    5: (-0.2256, 9.19, 2.86, 146.4, 3230.0),
    6: (25.4, 0.0943, 2.392, 14.2, -50.4),
    7: (-79.0, -4.337, 18.2, -41.3, 139.2),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.351, 0.2977, 1.525),  # 1
    (0.608, 0.0263, None),
    (0.0, 0.0643, None),
    (-0.3, 0.2768, 1.525),
    (-0.267, 0.0266, None),  # 5
    (2.751, 0.2097, 1.525),
    (1.122, 0.2814, None),
    (0.0, 0.1328, 1.5),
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
