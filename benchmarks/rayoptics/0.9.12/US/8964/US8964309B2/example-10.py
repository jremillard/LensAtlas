"""Miniature camera lens, 5 elements, 3.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.604, -0.00764923, -0.0661202, -0.0382529, 0.00362983, 0.0, 0.0),
    3: (0.0, -0.0976822, 0.166073, -0.197831, 0.0757434, 0.0, 0.0),
    4: (0.0, -0.0885508, 0.422964, -0.359857, 0.148005, 0.0, 0.0),
    5: (-19.882, 0.0801115, 0.1722, -0.183215, 0.129753, -0.0302117, 0.0),
    6: (-31.766, 0.0306089, -0.086184, 0.124178, -0.0567157, 0.0118947, 0.0),
    7: (36.593, -0.0835223, 0.0426093, -0.0692873, 0.0544965, -0.00409131, 0.0),
    8: (0.0, -0.022914, -0.0516946, 0.0335788, -0.0197439, -0.00494338, 0.0),
    9: (-6.269, -0.0967204, 0.0741646, -0.0222276, 0.0039206, -0.000556978, 0.0),
    10: (0.264, -0.0770196, 0.023565, 0.000370749, -0.00079011, 8.71061e-05, -2.26503e-06),
    11: (-8.819, -0.0718921, 0.0268757, -0.00885859, 0.00176551, -0.000203412, 9.98685e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.18, None),  # 1
    (1.658, 0.49, 1.53048),
    (-10.001, 0.08, None),
    (0.0, 0.3, 1.63415),
    (2.509, 0.27, None),  # 5
    (2.878, 0.38, 1.53048),
    (10.768, 0.55, None),
    (-3.464, 0.48, 1.53048),
    (-1.197, 0.48, None),
    (-4.0, 0.3, 1.53048),  # 10
    (1.25, 0.55, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.04, None),  # 13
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
