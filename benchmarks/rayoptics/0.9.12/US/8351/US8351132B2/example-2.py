"""Miniature camera lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.664, 0.00466296, -0.0136071, 0.0186875, -0.0206245, 0.0, 0.0),
    3: (0.385, -0.0490249, -0.0206081, 0.00738367, -0.00646151, 0.0, 0.0),
    4: (-0.006, -0.0601656, -0.0175157, 0.0169188, 0.00319289, 0.0, 0.0),
    5: (-0.418, 0.00274177, -0.00143877, -0.00405819, 0.0200314, -0.00518466, 0.0),
    6: (11.4, -0.000833075, -0.0179773, 0.00993857, -0.00163408, 0.0, 0.0),
    7: (13.555, -0.00459335, -0.0180069, -0.0114942, 0.0111751, 0.0, 0.0),
    8: (-3.508, -0.0593405, 0.00794457, 0.000839768, 0.000937291, 0.0, 0.0),
    9: (0.0, -0.050729, 0.0043814, 0.0028033, -0.000393085, 0.0, 0.0),
    10: (-9.446, -0.0547869, 0.0132154, -0.00318377, 0.000281705, 1e-06, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.24, None),  # 1
    (1.856, 1.07, 1.53367),
    (-5.641, 0.05, None),
    (53.01, 0.35, 1.6142),
    (2.714, 0.6, None),  # 5
    (-3.998, 0.39, 1.617),
    (-5.54, 0.57, 1.524),
    (-1.132, 0.31, None),
    (-6.676, 0.5, 1.53367),
    (1.553, 0.6, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.33, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
