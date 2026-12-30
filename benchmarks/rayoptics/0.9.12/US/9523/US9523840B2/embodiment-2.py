"""Miniature camera lens, 4 elements, 3.312 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (7.1967, 0.0003881, 0.0002969, -1.044e-05, 0.0),
    2: (0.1471, 0.00779, -0.0003024, 0.0006836, 0.0),
    3: (9.396, -0.003374, -0.0008706, 0.0001726, -8.132e-05),
    4: (1.0842, 0.0005767, 0.002122, -0.001058, 0.000213),
    6: (0.051, -0.0004225, 0.0001756, -0.0003422, 0.0),
    7: (-2.5091, 0.01039, 0.001169, -0.000728, 0.0),
    8: (-3.7936, 0.01336, 0.0005753, -0.000455, 0.0),
    9: (0.0, 0.06805, -0.01624, 0.004816, -0.0005549),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.555, 0.5, 1.5346),  # 1
    (2.594, 1.805, None),
    (6.52, 2.363, 1.5346),
    (-3.956, 0.0, None),
    (0.0, 0.62, None),  # 5
    (2.927, 1.981, 1.5346),
    (-2.234, 0.1, None),
    (-1.66, 0.606, 1.6142),
    (-17.286, 2.688, None),
    (0.0, 0.735, 1.5168),  # 10
    (0.0, 0.1, None),  # 11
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
