"""US8441744B2/embodiment-1: miniature camera lens, 4 elements, 4.27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.27 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.131, None),  # 1: stop
    (1.54615, 0.547, (1.544, 55.9)),
    (7.8501, 0.07, None),
    (-23.6407, 0.262, (1.544, 55.9)),
    (-5.1548, 0.388, None),  # 5
    (-1.26944, 0.676, (1.65, 21.4)),
    (-2.56757, 0.556, None),
    (1.91166, 0.85, (1.544, 55.9)),
    (1.88903, 0.8, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.631, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.696727, 2.75108e-03, -6.47529e-02, 1.57815e-01, -4.96029e-01, 2.37628e-01, 1.38137e-01, -3.34711e-01),
    3: (54.4708, -2.83902e-01, -1.71499e-01, 4.82137e-01, -2.56953e-01, -2.17433e-01, -9.49383e-02, 1.98731e-01),
    4: (-1.0, -3.54246e-01, 2.32364e-01, 5.27183e-01, -1.50755e-01, -2.94214e-01, -4.87397e-01, 6.09278e-01),
    5: (-1.0, -1.85908e-01, 2.60392e-01, 5.53542e-01, -8.82112e-01, 3.39222e-01, 1.40352e-02, -2.11255e-01),
    6: (-5.85916, -5.3984e-01, 7.05538e-01, -4.45739e-01, 1.15831e-01, -1.46536e-01, 1.7818e-01, -3.3754e-01),
    7: (0.943564, -1.73752e-01, 2.61171e-01, -1.22877e-01, 7.55238e-02, -1.55065e-02, -2.92932e-02, 1.67067e-02),
    8: (-7.98849, -1.63037e-01, 6.0469e-02, -9.26158e-03, 1.85516e-04, -1.97813e-04, -1.30795e-04, 5.79195e-05),
    9: (-5.66069, -9.6092e-02, 2.92936e-02, -6.18718e-03, 6.3293e-04, -1.75723e-05, -4.54229e-06, 1.19401e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
