"""Wide-angle lens, 4 elements, 1.29 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.8284, -1.5298, 2.7696, -3.8137, 3.6627, -2.2441, 0.76803, -0.11129, 0.0),
    2: (0.0, 1.2102, -1.7547, 1.1971, 26.924, -159.96, 444.65, -603.33, 310.29, 0.0),
    3: (0.0, -0.40935, 1.5143, -54.431, 638.12, -3840.8, 8833.9, 0.0, 0.0, 0.0),
    4: (-2.911, -0.33675, -5.8485, 91.612, -902.34, 5440.5, -20537.0, 47185.0, -60291.0, 32762.0),
    5: (-99.0, 0.2807, -1.4428, 6.5211, -22.062, 45.444, -54.447, 31.264, -2.4613, -3.1963),
    6: (-1.0, 0.8185, -3.3818, 9.2438, -8.7175, -15.138, 50.453, -58.298, 32.005, -6.9085),
    7: (0.0, -0.49718, -2.5831, 9.9428, -19.799, 24.918, -20.479, 9.95, -2.107, 0.0),
    8: (-1.5232, -1.1927, 1.9818, -2.3967, 2.096, -1.2879, 0.53023, -0.13558, 0.018707, -0.00098),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.774, 0.2989, 1.54),  # 1
    (4.2313, 0.6106, None),
    (6.5965, 0.5787, 1.55),
    (-1.3487, 0.2792, None),
    (4.429, 0.6898, 1.55),  # 5
    (-0.8826, 0.02, None),
    (1.6146, 0.365, 1.67),
    (0.6008, 0.3094, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3508, None),  # 10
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
