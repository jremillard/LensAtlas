"""Small fisheye lens, 5 elements, 0.68 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.2373, 0.009468, -4.193e-05, -2.262e-06),
    4: (2.1156, 0.02767, 0.004818, -0.000172),
    6: (-0.5661, -0.004924, -0.01366, -0.01204),
    7: (0.2531, 0.0405, -0.008343, -0.02707),
    10: (-1.1197, -0.07753, 0.01231, 0.3965),
    11: (-2.0218, -0.02403, 0.0587, 0.2138),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.469, 0.6, 1.5251),  # 1
    (4.605, 1.934, None),
    (-12.3, 0.573, 1.5251),
    (4.642, 0.533, None),
    (-5.585, 0.7, 1.5251),  # 5
    (1.539, 0.182, None),
    (1.547, 2.673, 1.6073),
    (2.794, 0.05, None),
    (0.0, 0.05, None),
    (0.952, 2.293, 1.5251),  # 10
    (-0.693, 0.4, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
