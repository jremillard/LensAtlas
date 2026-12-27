"""US8305697B1/embodiment-1: miniature camera lens, 5 elements, 4.71 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.71 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.53739, 0.797, (1.544, 55.9)),  # 1
    (-16.6377, -0.012, None),
    (0.0, 0.062, None),  # 3: stop
    (-25.0, 0.25, (1.634, 23.8)),
    (4.3291, 0.483, None),  # 5
    (-2.61924, 0.556, (1.634, 23.8)),
    (-4.4534, 0.206, None),
    (-1.91, 0.671, (1.544, 55.9)),
    (-0.88277, 0.336, None),
    (-3.4649, 0.38, (1.53, 55.8)),  # 10
    (2.18648, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.729, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.92801, 2.02214e-01, -1.35253e-01, 1.15076e-01, -6.87204e-02, 3.14053e-02, -1.44736e-02),
    2: (-50.0, -3.65441e-04, 6.10674e-02, -1.57861e-01, 1.72636e-01, -1.35006e-01, 5.45873e-02),
    4: (-0.0000000000000204669, -9.90794e-03, 4.35845e-02, 1.16899e-01, -4.16461e-01, 4.86323e-01, -1.73762e-01),
    5: (-19.8838, 5.94172e-03, -2.16465e-02, 2.41431e-01, -4.81951e-01, 4.20328e-01, -6.09037e-02),
    6: (-1.24756, -1.75802e-01, -7.84503e-02, 8.54835e-02, -7.26035e-02, 7.17985e-02, 0.0),
    7: (-0.349183, -8.95352e-02, -1.94835e-03, 6.44587e-02, -6.28067e-02, 3.22769e-02, 0.0),
    8: (0.627301, -1.63293e-02, 1.97902e-01, -1.74082e-01, 1.20971e-01, -7.12512e-02, 2.04461e-02),
    9: (-2.98637, -1.01288e-01, 1.55767e-01, -7.36168e-02, 2.66609e-02, -1.02812e-02, 1.86022e-03),
    10: (-50.0, 3.88577e-02, -3.60052e-02, 1.15951e-02, -9.2485e-04, -1.89115e-04, 2.79382e-05),
    11: (-18.1191, -4.35612e-02, 1.17905e-02, -4.53343e-03, 1.04319e-03, -1.13806e-04, 4.15334e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
