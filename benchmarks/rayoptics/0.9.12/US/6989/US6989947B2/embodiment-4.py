"""Camera lens, 3 elements, 1 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3613, -0.5624, 4.831, 5.968, 122.9),
    2: (8.597, 0.9734, 12.65, 2723.0, -69730.0),
    4: (0.6578, 3.746, -760.6, 63390.0, -1482000.0),
    5: (-0.2619, 7.677, -1.595, 104.6, 2072.0),
    6: (27.6, -0.08532, 1.128, 9.013, -21.56),
    7: (-69.57, -3.844, 12.62, -33.05, 103.9),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.348, 0.3062, 1.525),  # 1
    (0.578, 0.0346, None),
    (0.0, 0.0603, None),
    (-0.33, 0.2784, 1.525),
    (-0.275, 0.0139, None),  # 5
    (2.884, 0.2171, 1.525),
    (1.063, 0.251, None),
    (0.0, 0.1392, 1.5),
    (0.0, 0.1, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
