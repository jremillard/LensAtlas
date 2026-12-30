"""Camera lens, 4 elements, 12.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4606, -0.00095776, -0.00013906, -1.7316e-05, -3.9531e-06, 0.0, 0.0),
    3: (-60.7129, -0.00032613, -0.001591, 0.00026821, -1.6899e-05, 0.0, 0.0),
    4: (-27.2086, 0.0045629, -0.0013099, 0.00027187, -1.5392e-05, 0.0, 0.0),
    5: (-87.2996, -0.0056317, 0.0085925, -0.0017499, 0.00011178, 0.0, 0.0),
    6: (-8.2628, -0.031859, 0.015468, -0.00315, 0.00021747, 0.0, 0.0),
    7: (6.5794, -0.036185, 0.0091878, -0.0018097, 0.00014458, 0.0, 0.0),
    8: (27.8019, -0.051734, 0.003129, -0.00063174, 0.00055784, -0.00025819, 3.7214e-05),
    9: (6.0206, -0.040498, 0.0024209, 0.0011661, -0.00076995, 0.00017626, -1.7802e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6768, None),  # 1
    (4.0185, 2.1166, 1.546),
    (-27.4263, 0.0631, None),
    (-11.2348, 2.3963, 1.656),
    (37.165, 0.1, None),  # 5
    (9.1293, 1.01, 1.546),
    (9.4671, 1.265, None),
    (16.6904, 1.0908, 1.546),
    (5.5696, 0.6373, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 3.6409, None),  # 11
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
