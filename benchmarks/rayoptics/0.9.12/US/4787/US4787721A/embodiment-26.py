"""Camera lens, 5 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -5.9864e-07, -1.6716e-10, -3.9211e-13, 7.9566e-17, -1.2142e-19),
    10: (0.0, -7.9943e-08, -6.7728e-11, -3.8689e-14, 2.6571e-17, -3.5059e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (65.0, 6.0, 1.4914),  # 1
    (60.0, 1.5, None),
    (55.583, 10.79, 1.7725),
    (181.473, 4.85, None),
    (-154.441, 5.0, 1.75),  # 5
    (136.225, 13.51, None),
    (83.302, 9.7, 1.6968),
    (-94.795, 35.17, None),
    (-29.72, 5.7, 1.4914),
    (-71.302, 28.2563, None),  # 10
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
