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
    2: (-0.608, 0.00542282, -0.0132665, 0.0194497, -0.0191967, 0.0, 0.0),
    3: (-1.132, -0.0475171, -0.0213608, 0.00922856, -0.00673286, 0.0, 0.0),
    4: (-0.0, -0.0615188, -0.0179612, 0.0189328, 0.00180698, 0.0, 0.0),
    5: (-0.638, 0.00151281, -0.000749025, -0.0043651, 0.019349, -0.00518466, 0.0),
    6: (11.806, -0.00253073, -0.0222078, 0.00910678, -0.000828913, 0.0, 0.0),
    7: (12.64, 0.00654414, -0.0176564, -0.0190853, 0.0130128, 0.0, 0.0),
    8: (-3.428, -0.0643549, 0.0107122, -0.0032414, 0.00244934, 0.0, 0.0),
    9: (0.0, -0.0506133, 0.00536974, 0.00244905, -0.00035922, 0.0, 0.0),
    10: (-9.434, -0.0561038, 0.0138799, -0.00324067, 0.000279623, 1e-06, -1e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.24, None),  # 1
    (1.856, 1.08, 1.53367),
    (-5.955, 0.05, None),
    (-14338.301, 0.35, 1.6142),
    (2.873, 0.63, None),  # 5
    (-4.131, 0.39, 1.617),
    (-5.364, 0.53, 1.524),
    (-1.124, 0.31, None),
    (-6.298, 0.5, 1.53367),
    (1.575, 0.6, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.34, None),  # 12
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
