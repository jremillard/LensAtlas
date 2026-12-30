"""Camera lens, 4 elements, 1 mm, f/6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4
    1: (0.07, -0.068, 0.393),
    3: (-0.068, 0.019, -0.542),
    4: (0.143, -0.09, 1.643),
    5: (0.143, 0.09, -1.643),
    6: (-0.068, -0.019, 0.542),
    8: (0.07, 0.068, -0.393),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.21395, 0.094, 1.491),  # 1
    (1.0009, 0.008, None),
    (0.324992, 0.041, 1.584),
    (0.161917, 0.089, None),
    (-0.161917, 0.041, 1.584),  # 5
    (-0.324992, 0.005, None),
    (-1.0009, 0.094, 1.491),
    (-0.21395, 0.7939209, None),  # 8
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
