"""Small fisheye lens, 5 elements, 0.48 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-13.1716, 0.00592, -9.047e-06, -2.882e-06, 3.165e-09),
    4: (-2.0764, 0.01029, 0.001173, 0.0001466, -9.197e-07),
    6: (-0.5703, -0.003261, -0.002997, -0.0003647, 0.000123),
    9: (-0.8584, -0.09631, 0.5708, -1.542, 0.0),
    10: (-1.8216, 0.1697, 0.04693, 0.4896, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.734, 0.8, 1.5251),  # 1
    (7.308, 2.638, None),
    (81.463, 0.6, 1.5251),
    (1.434, 1.537, None),
    (-17.839, 0.7, 1.5251),  # 5
    (1.414, 0.409, None),
    (2.162, 4.05, 1.8467),
    (4.902, 0.1, None),
    (0.973, 1.57, 1.5251),
    (-0.985, 0.558, None),  # 10
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 12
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
