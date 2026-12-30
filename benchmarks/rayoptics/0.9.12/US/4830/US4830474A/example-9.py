"""Camera lens, 6 elements, 36.77 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, -0.003013, -2.207e-05, 4.169e-07, 2.947e-09, -1.751e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.23, 2.48, 1.7725),  # 1
    (78.71, 0.89, None),
    (-49.21, 1.32, 1.62004),
    (23.47, 1.74, None),
    (-72.98, 3.56, 1.7725),  # 5
    (-25.46, 1.77, None),
    (0.0, 2.4, None),
    (21.92, 2.1, 1.834),
    (-92.5, 1.47, None),
    (-25.32, 1.43, 1.71736),  # 10
    (24.99, 1.58, None),
    (-23.41, 3.66, 1.6935),
    (-12.89, 27.85149, None),  # 13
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
