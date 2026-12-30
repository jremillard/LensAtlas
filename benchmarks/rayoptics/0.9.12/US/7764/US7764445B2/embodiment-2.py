"""Camera lens, 3 elements, 1.41 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.16, -0.0803, 0.0, 0.0),
    4: (-20.6679, 1.1443, -0.3321, -2.1492),
    5: (-12.3249, 0.2591, -0.1614, 0.0952),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9178, 0.11, 1.59),  # 1
    (0.0, 0.4, 1.52),
    (0.0, 0.15, 1.48),
    (0.6762, 0.105, None),
    (0.7212, 0.22, 1.59),  # 5
    (0.0, 0.4, 1.52),
    (0.0, 0.55, None),  # 7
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
