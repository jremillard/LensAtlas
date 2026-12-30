"""Miniature camera lens, 7 elements, 6.606 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.081322, 0.001545, -0.00016566, 0.0022708, -0.0036225, 0.0033629, -0.0018633, 0.0005982, -0.00010167, 6.5036e-06),
    2: (-16.458, -0.0002647, -0.0023303, -0.0015616, 0.0033559, -0.0033293, 0.0020208, -0.00075212, 0.00015373, -1.3268e-05),
    3: (-97.502, -0.012718, 0.00086912, 1.2282e-06, 0.0054329, -0.0065983, 0.0042862, -0.0016389, 0.00034551, -3.0455e-05),
    4: (-3.1603, -0.0058598, 0.0075984, -0.009917, 0.02643, -0.032839, 0.024213, -0.010497, 0.0024656, -0.00023683),
    5: (87.86, -0.0073073, -0.0062523, 0.015333, -0.038041, 0.04902, -0.037369, 0.016815, -0.004151, 0.00043488),
    6: (-60.501, -0.020115, 0.0010418, 0.01283, -0.033661, 0.03453, -0.020266, 0.0069039, -0.0012468, 9.0618e-05),
    7: (-85.393, -0.057267, 0.021894, -0.015337, 0.003081, 0.0050603, -0.0058496, 0.0027646, -0.00060078, 4.8392e-05),
    8: (18.537, -0.049205, 0.018593, -0.015424, 0.0095607, -0.0036067, 0.0005932, 7.6467e-05, -4.0364e-05, 3.8618e-06),
    9: (-56.498, -0.010907, 0.01562, -0.020625, 0.013294, -0.0053856, 0.0013627, -0.0002117, 1.8719e-05, -7.207e-07),
    10: (-65.193, -0.034958, 0.027228, -0.026101, 0.015273, -0.0054164, 0.0011563, -0.00014417, 9.6558e-06, -2.6836e-07),
    11: (-10.302, -0.007016, -0.0019222, -0.0068638, 0.0046867, -0.0014626, 0.00025371, -2.4964e-05, 1.3057e-06, -2.8273e-08),
    12: (4.9352, 0.013875, -0.01399, 0.0018033, 0.00050038, -0.00023789, 4.19e-05, -3.8558e-06, 1.8305e-07, -3.5373e-09),
    13: (-0.59924, -0.010722, -0.0057146, 0.0030561, -0.00054014, 5.1813e-05, -2.9852e-06, 1.0361e-07, -2.0033e-09, 1.6609e-11),
    14: (-0.65115, -0.016436, -0.0015534, 0.00089955, -0.00014205, 1.2395e-05, -6.6962e-07, 2.2375e-08, -4.234e-10, 3.4555e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.368, 0.847, 1.5444),  # 1
    (5.832, 0.216, None),
    (12.259, 0.401, 1.67),
    (7.696, 0.343, None),
    (67.703, 0.54, 1.5346),  # 5
    (-43.389, 0.22, None),
    (31.087, 0.365, 1.661),
    (24.812, 0.752, None),
    (-28.932, 0.418, 1.5346),
    (-8.773, 0.162, None),  # 10
    (5.352, 0.552, 1.5661),
    (11.994, 1.08, None),
    (-3.343, 0.6, 1.5444),
    (12.922, 0.2, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.572, None),  # 16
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
