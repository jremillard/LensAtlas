"""Camera lens, 4 elements, 1 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.00058, 0.43921, -0.739, 1.9954, -1.2459),
    4: (0.06193, 0.49801, -1.185, 3.3501, -3.014),
    7: (0.00038, -0.14781, 4.3575, -2.2179, -7.0543),
    8: (-0.19681, 0.43212, 1.7543, -3.9582, 16.421),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.5945, 0.1562, 1.51823),  # 1
    (0.9375, 0.1562, None),
    (3.5022, 0.714, 1.7433),
    (-1.0881, 0.658, None),
    (12.6054, 0.1339, 1.9229),  # 5
    (2.4901, 0.0335, None),
    (13.1652, 0.7656, 1.497),
    (-0.6009, 0.9371, None),
    (0.0, 0.2901, 1.5168),
    (0.0, 0.045513, None),  # 10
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
