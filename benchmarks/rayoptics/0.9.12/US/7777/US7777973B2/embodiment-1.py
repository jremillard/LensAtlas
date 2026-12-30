"""Miniature camera lens, 4 elements, 4.8 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.062193, -0.0162552, -0.00552733, -0.02518, 0.0276464, -0.0236928),
    3: (0.0, -0.0183882, -0.00754492, -0.0264668, 0.0110351, -0.00551816),
    6: (-0.468375, -0.0625088, -0.086066, 0.184654, -0.147045, 0.0529697),
    7: (0.68031, -0.146192, 0.0962949, -0.0306657, 0.018047, -0.00187781),
    8: (-6.312525, -0.0651373, 0.02011113, -0.00276819, 7.665e-06, 2.11259e-05),
    9: (-3.741125, -0.0397781, 0.00618371, -0.000497931, -1.36965e-05, 2.02135e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (2.15644, 0.963121, 1.53),
    (-3.86786, 0.1, None),
    (-23.86737, 0.341086, 1.755),
    (4.27838, 0.676298, None),  # 5
    (-1.58816, 0.410158, 1.6127),
    (-2.35679, 0.524788, None),
    (1.8588, 1.294468, 1.53),
    (2.04959, 0.458366, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.781682, None),
    (0.0, 0.020678, None),  # 12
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
