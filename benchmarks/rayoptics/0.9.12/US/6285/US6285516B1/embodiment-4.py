"""Camera lens, 6 elements, 7.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0031219, -0.003724259, 0.0002043428, -7.026712e-05, 4.129832e-06),
    2: (-0.5079924, -0.0001764746, 0.0006009977, -0.0001891236, 1.52388e-05),
    6: (-1.1099498, 0.002851851, 0.0008697337, -0.0001391654, 4.380509e-06),
    7: (-0.6719766, 0.003272193, 0.0002910208, 2.826309e-05, -6.524601e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.8988, 0.5, 1.64769),  # 1
    (4.0657, 0.43298, None),
    (6.5519, 1.86619, 1.83481),
    (-4.9689, 0.61101, None),
    (0.0, 2.25385, None),  # 5
    (-6.3929, 1.3107, 1.8061),
    (-3.8413, 0.47143, None),
    (-4.3369, 0.5, 1.84666),
    (12.9974, 0.29051, None),
    (28.3278, 2.88018, 1.83481),  # 10
    (-5.4467, 4.86058, None),
    (0.0, 1.78, 1.5168),
    (0.0, -0.04371888, None),  # 13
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
