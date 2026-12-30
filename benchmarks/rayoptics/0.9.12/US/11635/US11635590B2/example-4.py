"""Miniature camera lens, 5 elements, 0.94 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (15.5024, 0.43552, -0.59043, 0.59369, -0.43638, 0.22569, -0.078938, 0.017693, -0.0022909, 0.00013045),
    2: (0.2382, 0.50811, -0.055977, -2.4948, 7.9717, -13.543, 13.937, -8.634, 2.9568, 0.43006),
    3: (1.3513, -0.26156, 0.97733, -22.308, 197.31, -1035.1, 2886.7, -3214.9, -1995.8, 5340.6),
    4: (0.2088, 0.32183, -4.7288, 59.231, -477.14, 2387.8, -7612.4, 15029.0, -16715.0, 7985.8),
    5: (-99.0, -0.8015, -2.9694, 49.864, -397.16, 1923.1, -5815.5, 10550.0, -10211.0, 3931.6),
    6: (0.5931, -0.69443, -2.8844, 28.101, -141.77, 407.0, -553.02, 236.35, -189.39, 505.86),
    7: (-99.0, 0.96374, -4.8783, 12.703, 31.364, -488.88, 2222.3, -4960.7, 5355.2, -2179.0),
    8: (-0.1871, 1.1652, -14.644, 131.5, -757.21, 2955.7, -7741.3, 12980.0, -12509.0, 5225.8),
    9: (-0.748, -0.33553, -11.97, 77.612, -290.28, 666.0, -810.57, 83.503, 1001.0, -875.78),
    10: (-1.0695, -0.80195, -3.9238, 27.459, -88.319, 175.78, -224.7, 179.04, -80.797, 15.744),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.6617, 0.3949, 1.54),  # 1
    (1.7626, 2.0586, None),
    (1.1371, 0.7812, 1.54),
    (-1.0253, 0.03, None),
    (-50.0, 0.3, 1.64),  # 5
    (1.0753, 0.108, None),
    (-50.0, 0.5193, 1.59),
    (-0.8777, 0.03, None),
    (1.4571, 0.3, 1.64),
    (0.7719, 0.1795, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3867, None),  # 12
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
