"""Wafer-level camera lens, 6 layers. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.76727, 0.17087, 0.13369, 0.182595, 0.46112, 0.0, 0.0),
    3: (22.07637, -0.02275, 0.23292, -1.01363, 1.840486, 0.0, 0.0),
    5: (0.0, -0.55893, 1.22802, -14.227, 44.90806, -50.3873, -85.0274),
    7: (7.00271, -0.07828, 0.08154, -0.13674, 0.09356, -0.03135, 0.00411),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.827401599, 0.28, 1.515),  # 1
    (0.0, 0.5, 1.516),
    (0.0, 0.025, 1.596),
    (2.60157704, 0.327522488, None),
    (-2.371180719, 0.189580412, 1.596),  # 5
    (0.0, 0.9, 1.516),
    (0.0, 0.38502141, 1.596),
    (25.44127032, 0.2, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.049, None),  # 10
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
