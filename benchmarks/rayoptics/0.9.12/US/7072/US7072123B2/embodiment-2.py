"""Camera lens, 3 elements, 100 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (0.0, -8.1934e-05, -1.2208e-06, -1.4862e-08, 2.6308e-11, -3.7054e-14),
    3: (0.0, 0.0, -6.4467e-06, -2.9551e-09, 6.9281e-12, -7.1618e-15),
    4: (-0.939, 0.0, -5.2026e-06, 2.8839e-08, -2.023e-11, 5.9253e-15),
    5: (-6.627, 0.0, -9.9438e-06, 1.3874e-08, -5.5565e-12, 8.2118e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 7.04, None),  # 1
    (102.557, 25.34, 1.53039),
    (-54.191, 16.05, None),
    (-19.06, 25.62, 1.58364),
    (-37.325, 2.82, None),  # 5
    (126.252, 44.77, 1.713),
    (0.0, 18.0, None),
    (0.0, 14.13, 1.54212),
    (0.0, 26.00159, None),  # 9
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
                coefs=[*terms],  # starts with r^2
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
