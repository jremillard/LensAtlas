"""Small fisheye lens, 5 elements, 0.49 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.8611, 0.006034, -2.982e-05, -4.066e-06),
    4: (0.0655, 0.009444, 0.0002192, 0.0002688),
    6: (-0.289, 0.004438, -0.005356, -0.001505),
    7: (0.8734, 0.01268, 0.002411, -0.001368),
    10: (-1.0831, -0.01021, 0.207, -0.7261),
    11: (-2.4427, 0.1265, 0.3396, 0.1159),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.977, 0.7, 1.5251),  # 1
    (3.497, 2.706, None),
    (-381.03, 0.5, 1.5251),
    (2.676, 1.0, None),
    (239.374, 0.6, 1.5251),  # 5
    (1.466, 0.425, None),
    (2.431, 4.428, 1.6073),
    (7.565, 0.05, None),
    (0.0, 0.05, None),
    (0.985, 1.71, 1.5251),  # 10
    (-1.365, 0.623, None),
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
