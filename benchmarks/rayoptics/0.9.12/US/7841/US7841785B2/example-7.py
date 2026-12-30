"""Camera lens, 5 elements, 2.927 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0195, -0.00075, 0.122, -0.164, 0.89, -2.19, 4.9, 0.0, 0.0, 0.0),
    4: (24.3, 0.122, -0.491, 1.15, 0.023, -8.87, -3.57, -185.0, 843.0, 0.0),
    5: (10.9, 0.212, -1.32, 1.69, -3.12, 2.7, 28.2, 41.9, -1280.0, 5.02),
    8: (-136.0, -0.118, -0.0471, 0.001, -0.0352, -0.00631, -0.000261, 0.014, 0.0375, 0.0289),
    11: (-106.0, -0.122, 0.0134, -0.0188, -0.0151, 0.00797, 0.00414, -0.00386, 0.000295, 7.25e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.798, 0.339, 1.5071),  # 1
    (0.0, 0.308, 1.5508),
    (0.0, 0.109, 1.5737),
    (2.618, 0.207, None),
    (-1.816, 0.099, 1.5737),  # 5
    (0.0, 0.375, 1.5508),
    (0.0, 0.1, None),
    (3.325, 0.104, 1.5071),
    (0.0, 0.304, 1.5531),
    (0.0, 0.572, 1.5071),  # 10
    (3.856, 0.658, None),
    (0.0, 0.006154, None),  # 12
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
