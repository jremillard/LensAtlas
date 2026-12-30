"""Near-infrared lens, 4 elements, 2.4818 mm, f/2.199. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.0749, 0.445, -2.53, 4.22, 0.212, -13.2, 0.0),
    3: (0.0, -0.257, -0.599, -3.33, 13.2, -22.5, 15.6, 0.0),
    4: (0.0, -0.248, -1.72, 2.75, -0.825, 3.75, 0.0, 0.0),
    5: (0.0, 0.0388, 0.413, -4.23, 19.2, -34.5, 26.4, 0.0),
    6: (0.0, 0.159, -0.561, 0.247, 1.68, -0.922, -2.76, 0.0),
    7: (-0.77041, 0.859, -2.08, 4.19, -5.2, 5.27, -2.48, 0.0),
    8: (3.352184, -0.483, 0.139, 0.36, -0.523, 0.285, -0.0568, 0.0),
    9: (-5.69912, -0.351, 0.356, -0.296, 0.155, -0.0456, 0.00441, 0.000471),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12476, None),  # 1
    (1.096272, 0.489626, 1.536),
    (9.392786, 0.114955, None),
    (-5.3966, 0.24, 1.536),
    (30.94121, 0.304479, None),  # 5
    (-1.19525, 0.455357, 1.536),
    (-0.6169, 0.136123, None),
    (2.878439, 0.309657, 1.536),
    (0.713182, 0.514822, None),
    (0.0, 0.21, 1.5115),  # 10
    (0.0, 0.3, None),  # 11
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
