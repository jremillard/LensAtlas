"""Miniature camera lens, 3 elements, 4.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (10.3994, -0.0807407, 0.0448985, -0.395718, 0.380434),
    3: (-4.63697, -0.275335, 0.24466, -0.213547, 0.0685467),
    4: (-2.02576, -0.0795402, 0.188531, -0.185872, 0.0808186),
    5: (0.0441681, 0.0182612, 0.0304258, -0.0131251, 0.00220164),
    6: (-6.30152, 0.0040827, -0.000283674, 5.69613e-05, -3.41579e-06),
    7: (-30.3996, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (4.389, 1.3, 1.63246),
    (-1.201, 0.31, None),
    (-0.814, 1.0, 1.7143),
    (-6.908, 0.7, None),  # 5
    (2.297, 1.45, 1.63246),
    (9.708, 0.5, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.920712, None),  # 9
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
