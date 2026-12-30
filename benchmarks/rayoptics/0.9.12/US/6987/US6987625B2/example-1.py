"""Camera lens, 3 elements, 5.14 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.5097, 0.072970845, 0.007626011, 0.0, 0.0),
    2: (0.9109, 0.058065758, -0.015618288, 0.04722669, 0.0),
    3: (0.0, -0.022531811, 0.0, 0.0, 0.0),
    4: (-0.892, -0.013135149, 0.011132169, 0.0, 0.0),
    5: (0.0, -0.085129015, 0.012008824, 0.0, 0.0),
    6: (0.0, -0.073321707, 0.011080802, -0.0012612973, 4.6066465e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.633, 1.1, 1.525),  # 1
    (3.179, 0.66, None),
    (-4.2, 1.1, 1.525),
    (-1.537, 0.2, None),
    (-4.059, 0.7, 1.585),  # 5
    (5.947, 1.0, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.6869862, None),  # 8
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
