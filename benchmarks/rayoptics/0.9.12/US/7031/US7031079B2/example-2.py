"""Camera lens, 3 elements, 5.403 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.54336, 0.0050687, 0.0008499, -1.3419e-05, 4.5261e-05),
    2: (12.638, 0.012538, -0.0040314, 0.0029052, -0.00063264),
    4: (1.0, -0.017811, -0.044803, 0.025403, -0.0027515),
    5: (-0.71504, -0.00090398, 0.0058812, -0.0040268, 0.0010098),
    6: (-1.0, -0.060414, 0.01591, -0.001085, -9.0198e-05),
    7: (-6.2095, -0.030068, 0.0030856, -0.00017047, 1.0885e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.427, 1.256, 1.58913),  # 1
    (13.824, 0.643, None),
    (0.0, 0.972, None),
    (-3.551, 1.64, 1.53048),
    (-1.328, 0.1, None),  # 5
    (-31.222, 1.584, 1.5834),
    (2.125, 0.8, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.5308613, None),  # 9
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
