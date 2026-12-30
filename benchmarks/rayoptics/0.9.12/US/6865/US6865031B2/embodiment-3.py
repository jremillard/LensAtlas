"""Camera lens, 6 elements, 10 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.46079, -7.102e-05, 1.9615e-05, -2.0601e-06, 7.2364e-08),
    11: (-225.65, 0.00024425, -8.6422e-07, 8.4801e-09, -1.3355e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.479, 1.27, 1.58313),  # 1
    (4.156, 1.02, None),
    (6.918, 2.18, 1.883),
    (27.081, 2.38, None),
    (0.0, 2.2, None),  # 5
    (0.0, 0.52, None),
    (-5.756, 0.7, 1.84666),
    (191.732, 3.38, 1.7725),
    (-6.414, 0.13, None),
    (11.399, 2.55, 1.6691),  # 10
    (-93.263, 2.54, None),
    (0.0, 2.81, 1.51633),
    (0.0, 5.771612, None),  # 13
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
