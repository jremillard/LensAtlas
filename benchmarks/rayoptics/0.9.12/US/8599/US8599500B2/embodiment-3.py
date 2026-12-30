"""Camera lens, 6 elements, 22.99 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 4.68271e-05, -7.49722e-08, 3.11817e-09, -1.79903e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-23.416, 1.0, 1.54814),  # 1
    (128.083, 0.1, None),
    (23.801, 1.74, 1.883),
    (-44.679, 0.8, None),
    (0.0, 3.81, None),  # 5
    (-9.949, 0.8, 1.80518),
    (26.658, 2.78, 1.883),
    (-24.229, 0.1, None),
    (270.532, 3.23, 1.854),
    (-15.271, 10.99, None),  # 10
    (-11.494, 1.2, 1.48749),
    (-24.356, 6.474, None),
    (0.0, 1.3, 1.5168),
    (0.0, 0.499613, None),  # 14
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
