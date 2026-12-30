"""Camera lens, 6 elements, 17 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000273421, 9.5762e-06, -5.17927e-07, 4.42696e-08, -1.46086e-09, 2.35256e-11),
    10: (0.0, 0.000138887, -5.0777e-06, 0.0, 0.0, 0.0, 0.0),
    11: (11.77417, 0.000626999, 1.153e-05, -2.66704e-07, 1.30462e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.439, 0.7, 1.55332),  # 1
    (11.871, 2.65, None),
    (-18.019, 0.61, 1.64769),
    (8.316, 2.48, 1.883),
    (-21.55, 0.9, None),  # 5
    (0.0, 1.11, None),
    (12.474, 2.65, 1.883),
    (-8.112, 0.5, 1.68893),
    (11.685, 1.48, None),
    (-17.538, 1.0, 1.80625),  # 10
    (-19.9, 11.493, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.699293, None),  # 13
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
