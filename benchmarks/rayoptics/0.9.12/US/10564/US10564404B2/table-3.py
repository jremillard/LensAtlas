"""Camera lens, 9 elements, 0.72 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.036  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.05230175, -0.0129026, 0.002718709, -0.0004867408, 3.612638e-05),
    4: (0.01855, 0.02876307, 0.05488615, -0.06310769, 0.04486594, -0.01120746),
    7: (0.0, -0.02900078, 0.007151029, -0.0005049141, 0.0, 0.0),
    8: (0.0, 0.0006977398, 0.001542743, 0.000464498, 0.0, 0.0),
    16: (0.0, -0.03531898, 0.01572334, 0.02221693, 0.0, 0.0),
    17: (0.0, 0.03143398, -0.001590325, 0.06424623, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.77, 0.37, 1.835),  # 1
    (2.148, 1.27, None),
    (-14.453, 0.24, 1.74),
    (1.904, 1.25, None),
    (-2.613, 0.18, 1.593),  # 5
    (21.686, 0.16, None),
    (3.047, 0.84, 1.805),
    (-3.469, 0.42, None),
    (0.0, 1.21, 2.001),
    (0.0, 1.21, 2.001),  # 10
    (0.0, 0.42, None),
    (0.0, 0.08, None),
    (1.505, 0.49, 1.729),
    (-5.142, 0.11, 1.847),
    (1.524, 0.07, None),  # 15
    (1.951, 0.39, 1.689),
    (-3.628, 1.02, None),
    (0.0, 0.16, 1.517),
    (0.0, 0.16, None),
    (0.0, 0.26, 1.517),  # 20
    (0.0, 0.28, None),  # 21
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
