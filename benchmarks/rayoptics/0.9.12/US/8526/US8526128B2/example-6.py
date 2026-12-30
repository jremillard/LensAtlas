"""Camera lens, 9 elements, 16.5 mm, f/2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.82  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-0.562, 9.683e-05, 1.527e-06, 9.114e-09, 2.182e-11, 4.684e-12, 0.0, 0.0, 0.0),
    18: (1.983, 0.000114, -2.788e-07, 1.672e-08, -2.084e-10, 9.983e-13, 4.464e-15, -6.342e-17, 1.7e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.37, 0.9, 1.4875),  # 1
    (7.38, 6.19, None),
    (-17.41, 1.09, 1.72),
    (-71.59, 0.1, None),
    (27.5, 2.82, 1.883),  # 5
    (-18.41, 0.16, None),
    (-16.65, 0.8, 1.8467),
    (-30.89, 2.15, None),
    (0.0, 4.99, None),
    (19.96, 3.54, 1.883),  # 10
    (-22.52, 0.1, None),
    (-36.72, 0.8, 1.5927),
    (25.84, 2.88, None),
    (-13.25, 0.8, 1.8467),
    (33.34, 3.3, 1.883),  # 15
    (-28.69, 0.1, None),
    (-856.38, 2.32, 1.864),
    (-25.13, 13.3, None),
    (0.0, 2.5, 1.5168),
    (0.0, 0.470617, None),  # 20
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
