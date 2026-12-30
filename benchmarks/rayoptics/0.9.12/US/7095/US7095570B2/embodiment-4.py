"""Camera lens, 4 elements, 4.65 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (11.103, -0.014213, 0.0086552, 0.0),
    2: (-3397.4, -0.00089603, 0.016841, 0.0),
    4: (0.10519, 0.02257, -0.0077753, 0.0),
    5: (0.0, -0.013744, -0.0081406, 0.0),
    6: (-0.88511, 0.15727, -0.018466, 0.0062187),
    7: (-0.91798, 0.033812, 0.012347, 0.00018772),
    8: (-9.0831, 0.0061655, -0.00073921, 0.0),
    9: (-186170000000.0, 0.011536, -0.0013339, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.61, 0.5, 1.6889),  # 1
    (-27.14, 0.05, None),
    (0.0, 0.05, None),
    (3.02, 1.15, 1.5891),
    (-4.49, 1.62, None),  # 5
    (-0.6, 0.5, 1.5839),
    (-1.05, 0.05, None),
    (2.52, 1.58, 1.5256),
    (134.8, 1.51, None),  # 9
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
print(json.dumps(out))
