"""Miniature camera lens, 5 elements, 5.683 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.62906695, -0.001586546, -0.0021667106, 0.0023593282, -0.0029911897, 0.0, 0.0),
    2: (7.429369, 0.003509336, -0.0069489026, 0.0052241357, -0.0038865372, 0.0, 0.0),
    6: (-30.906645, -0.0034341795, -0.018976439, -0.0015164448, 0.0027381624, -0.00063827435, 0.0),
    7: (-7.6192476, -0.073365905, 0.023122915, -0.0097970961, 0.0016668017, 0.00010266339, 0.0),
    8: (-150.23362, -0.079259423, 0.0097681842, 0.0054529934, -0.0019969607, 0.00025354538, -1.1464844e-05),
    9: (-6.9782751, -0.056644332, 0.014102023, -0.0022223547, 0.00018282794, -6.8001721e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.689, 0.7, 1.58),  # 1
    (-9.018, 0.06, None),
    (-42.607, 0.65, 1.697),
    (-5.138, 0.35, 1.62),
    (3.482, 1.25, None),  # 5
    (-10.116, 0.75, 1.53),
    (-1.824, 0.54, None),
    (-5.637, 0.7, 1.53),
    (2.912, 1.0, None),
    (0.0, 0.145, 1.5168),  # 10
    (0.0, 0.37, None),  # 11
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
