"""Miniature camera lens, 3 elements, 2.14 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.42473, -0.20496, 2.1503, -17.662, 22.628, -19.257, -1.2755e-06, 0.0),
    3: (-30.0, -0.79667, -6.0912, 87.562, -249.11, -270.66, 1.697e-06, 0.0),
    4: (1.1896, -0.66702, 10.27, -48.091, 416.58, -1520.6, -9.282e-07, 0.0),
    5: (-1.0, 0.43515, 3.9313, 2.7115, 40.83, -114.75, 1.4162e-06, 0.0),
    6: (-1.0, -0.91762, -3.0202, 13.961, -12.014, -129.3, 5.692, 716.13),
    7: (-1.7997, -0.51024, 0.27337, -0.28671, 0.17003, 0.067191, -0.43943, 0.26438),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.077, None),  # 1
    (0.744, 0.373, 1.544),
    (-5.064, 0.047, None),
    (-1.949, 0.24, 1.64),
    (43.745, 0.399, None),  # 5
    (-18.07, 0.635, 1.535),
    (1.998, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.257, None),  # 9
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
