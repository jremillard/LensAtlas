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
    1: (-1.159, 0.045318641, 0.022694786, 0.0, 0.0),
    2: (4.7197, 0.03622459, -0.052219612, 0.096692741, 0.0),
    3: (0.0, -0.067798632, 0.0, 0.0, 0.0),
    4: (-0.9476, -0.0020856033, 0.0092372441, 0.0, 0.0),
    5: (0.0, 0.0014251256, 0.0008615364, 0.0, 0.0),
    6: (0.0, -0.018960241, -0.0027002193, 0.00083701156, -9.0957841e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.493, 1.1, 1.525),  # 1
    (2.636, 0.68, None),
    (-3.491, 1.1, 1.525),
    (-1.721, 0.29, None),
    (-4.311, 0.7, 1.585),  # 5
    (12.311, 0.9, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.5952481, None),  # 8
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
