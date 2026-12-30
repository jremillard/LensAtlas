"""Small fisheye lens, 5 elements, 0.48 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.6673, 0.005912, -1.212e-05, -3.094e-06, 2.243e-09),
    4: (-1.8884, 0.01686, 0.002943, 9.396e-05, -0.0001017),
    6: (-0.4719, 0.01215, -0.00291, 0.0004902, -0.0002838),
    10: (-0.5381, -0.03476, 0.3167, -0.5421, 0.0),
    11: (-154.8999, 0.3382, -0.05465, 2.429, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.458, 0.8, 1.5251),  # 1
    (4.691, 2.753, None),
    (42.181, 0.6, 1.5251),
    (1.519, 1.62, None),
    (-25.338, 0.7, 1.5251),  # 5
    (1.469, 0.444, None),
    (2.558, 4.3, 1.9068),
    (8.657, 0.239, None),
    (0.0, 0.05, None),
    (0.891, 1.151, 1.5891),  # 10
    (-5.0, 0.718, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
