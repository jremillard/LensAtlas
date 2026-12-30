"""Camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.3589e-06, 2.1943e-11, -1.2365e-13, -9.0639e-17, 8.4105e-20),
    9: (0.0, 1.1637e-06, 9.2487e-10, 1.893e-11, -5.163e-14, 7.3966e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.479, 11.44, 1.7725),  # 1
    (124.828, 4.43, None),
    (-159.644, 4.77, 1.76182),
    (103.019, 5.84, None),
    (233.488, 4.43, 1.4914),  # 5
    (322.928, 2.94, None),
    (80.815, 10.56, 1.62135),
    (-91.73, 29.68, None),
    (-25.829, 3.82, 1.4914),
    (-100.227, 0.5, None),  # 10
    (-201.268, 7.04, 1.77551),
    (-100.433, 25.63314, None),  # 12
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
