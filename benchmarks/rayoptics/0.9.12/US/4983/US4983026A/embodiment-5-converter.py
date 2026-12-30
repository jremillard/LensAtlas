"""Camera lens, 7 elements, 68 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.2491e-05, -4.2177e-08, 1.1229e-08, 4.4337e-13, -8.5153e-17),
    10: (0.0, 0.00012975, 1.6095e-06, 2.7366e-08, -2.3507e-12, -4.3704e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.965, 4.5, 1.6968),  # 1
    (24.785, 1.8, None),
    (-35.651, 1.2, 1.64769),
    (11.098, 1.1, None),
    (19.423, 4.0, 1.7725),  # 5
    (-19.423, 0.15, None),
    (-28.159, 1.3, 1.4914),
    (-91.526, 1.3, None),
    (0.0, 1.8, None),
    (-3334.333, 1.9, 1.584),  # 10
    (-18.682, 1.0, None),
    (-14.322, 2.43, 1.5927),
    (-6.557, 1.22, 1.85),
    (-38.379, 36.965, None),  # 14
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
