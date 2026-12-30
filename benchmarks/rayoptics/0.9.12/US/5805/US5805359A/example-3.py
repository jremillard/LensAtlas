"""Camera lens, 8 elements, 28.25 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.8662e-05, -9.0746e-08, 4.2961e-11, -1.3627e-12),
    13: (0.0209, -5.209e-05, 1.0416e-06, -1.034e-08, 4.5398e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.5055, 2.0, 1.52249),  # 1
    (19.9011, 13.269, None),
    (29.1262, 2.5, 1.7725),
    (19.5699, 0.699, None),
    (20.9244, 5.818, 1.7725),  # 5
    (-17.4414, 0.83, 1.58267),
    (69.1493, 2.95, None),
    (0.0, 2.932, None),
    (-109.8322, 2.0, 1.62364),
    (32.772, 5.945, 1.744),  # 10
    (-10.2665, 2.7, 1.80518),
    (-21.9703, 13.056, None),
    (-12.6035, 1.65, 1.48749),
    (-27.3282, 9.888926, None),  # 14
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
