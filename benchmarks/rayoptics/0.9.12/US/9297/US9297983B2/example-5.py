"""Camera lens, 7 elements, 22.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.25833, 8.0981e-05, 1.6611e-06, -3.8946e-08, 5.5366e-10, 0.0),
    11: (1.00576, 0.00020837, 6.3197e-07, 2.9157e-08, -4.2712e-10, 5.2455e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.91, 1.2, 1.6889),  # 1
    (21.954, 0.1, None),
    (13.854, 3.3, 1.883),
    (-16.8271, 0.8, 1.62004),
    (-119.228, 0.1, None),  # 5
    (0.0, 3.78, None),
    (-235.358, 1.54, 1.883),
    (-20.874, 2.24, None),
    (-11.476, 0.8, 1.5927),
    (13.496, 4.41, 1.8514),  # 10
    (-12.514, 0.25, None),
    (-18.8618, 0.8, 1.7174),
    (43.3739, 13.46, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.467451, None),  # 15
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
