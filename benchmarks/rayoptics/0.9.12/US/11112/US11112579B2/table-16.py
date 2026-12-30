"""Camera lens, 4 elements, 12.39 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4528, -0.00087927, -0.00017372, -7.8794e-06, -4.8667e-06, 0.0, 0.0),
    3: (-55.7342, 0.00019857, -0.0020234, 0.00043986, -3.5462e-05, 0.0, 0.0),
    4: (-26.3067, 0.0045195, -0.0018244, 0.00046683, -3.5331e-05, 0.0, 0.0),
    5: (-99.0, 0.00039446, 0.004686, -0.00080377, 3.7516e-05, 0.0, 0.0),
    6: (-52.0706, -0.025836, 0.011621, -0.002198, 0.00011528, 0.0, 0.0),
    7: (1.6587, -0.036963, 0.0092692, -0.0020189, 0.00015033, 0.0, 0.0),
    8: (-65.9621, -0.0503, 0.0052044, -0.0036358, 0.0020647, -0.00068624, 8.531e-05),
    9: (6.4171, -0.039352, 0.0041385, -0.00040156, -8.3119e-05, 2.5457e-05, -3.2518e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5348, None),  # 1
    (4.1319, 2.1228, 1.546),
    (-9.6395, 0.076, None),
    (-6.9756, 2.437, 1.656),
    (-23.8834, 0.0743, None),  # 5
    (27.0922, 1.01, 1.546),
    (9.1956, 1.3154, None),
    (20.5453, 1.135, 1.546),
    (6.0029, 0.573, None),
    (0.0, 0.21, 1.517),  # 10
    (0.0, 3.5766, None),  # 11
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
