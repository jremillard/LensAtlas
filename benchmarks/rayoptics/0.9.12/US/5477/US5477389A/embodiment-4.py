"""Wide-angle lens, 8 elements, 3.8 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.0001319, 8.297e-08, -6.5098e-12, -1.0199e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.744, 2.0, 1.7725),  # 1
    (8.885, 4.4, None),
    (34.062, 1.8, 1.83481),
    (9.698, 3.13, None),
    (-25.885, 1.44, 1.8044),  # 5
    (11.491, 6.66, 1.84666),
    (-24.688, 16.14, None),
    (-1896.202, 5.06, 1.6691),
    (-15.207, 0.1, None),
    (159.406, 1.5, 1.84666),  # 10
    (12.35, 8.02, 1.6968),
    (-35.361, 2.85, None),
    (48.044, 4.96, 1.7725),
    (-24.043, 5.94, None),
    (0.0, 6.0, 1.49782),  # 15
    (0.0, 0.001553, None),  # 16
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
