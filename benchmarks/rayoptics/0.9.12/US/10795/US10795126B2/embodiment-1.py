"""Miniature camera lens, 6 elements, 4.142 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.20249, -0.015428041, -0.000178949, -0.013656701, 0.01435584, -0.009195672, 0.002907094, -0.001579928),
    2: (-0.52186, -0.036923944, -0.002364246, 0.000853028, -0.004370303, -0.01038992, 0.00571986, -0.003339029),
    3: (-5.9898, 0.03455953, -0.040884978, 0.000992382, 0.03631245, -0.065131128, 0.029770727, -0.006519331),
    4: (34.622, -0.042647448, -0.030153857, -0.030103765, 0.053949256, -0.061721515, 0.024287835, -0.00158156),
    5: (-87.497, -0.084310139, -0.041277888, -0.0540273, -0.005469578, 0.026435228, 0.003596693, -0.002194452),
    6: (-33.549, -0.055510892, 0.041927937, -0.14075264, 0.15079858, -0.087599637, 0.020718678, 0.000693048),
    7: (3.9999, -0.030829924, 0.0377289, 0.068611789, -0.056649766, -0.011476166, 0.021779831, -0.004409714),
    8: (-0.35152, 0.012966801, -0.035469947, 0.0544008, -0.037539066, 0.015999377, -0.002388634, 0.000337759),
    9: (-6.9365, 0.012000459, -0.18684903, 0.36548112, -0.43554324, 0.30329521, -0.11065139, 0.016045737),
    10: (-4.021, -0.15259646, 0.2441566, -0.25744355, 0.17092834, -0.063920236, 0.0123, -0.000961),
    11: (-7.303, -0.15259646, 0.030167585, -0.002065044, -0.000262194, 1.37e-05, 7.15e-06, -6.96e-07),
    12: (-5.5013, -0.11244939, 0.017101392, -0.002925497, 0.000305254, -1.7e-05, 4.24e-07, -1.09e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.836, 0.319, 1.546),  # 1
    (1.904, 0.092, None),
    (2.158, 0.541, 1.514),
    (8.334, 0.299, None),
    (8.817, 0.217, 1.5591),  # 5
    (8.741, 0.266, None),
    (-3.059, 0.511, 1.6902),
    (-1.65, 0.079, None),
    (-1.49, 0.401, 1.7097),
    (-3.692, 0.24, None),  # 10
    (1.343, 0.732, 1.7102),
    (1.302, 0.811, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.79, None),  # 14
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
