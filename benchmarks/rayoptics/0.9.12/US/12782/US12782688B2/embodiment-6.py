"""US12782688B2/embodiment-6: ten-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

A15 = (-0.590496, 2.664e-03, -3.393e-04, 2.137e-05, -7.212e-07, 1.211e-08, -8.299e-11, 0)

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.19, (1.517, 64.2)),
    (4.343, 2.017, None),
    (0.0, 0.138, None),
    (3182.6857, 3.3, (1.656, 21.3)),
    (-14.3152, 0.384, None),
    (0.0, 0.773, None),  # stop
    (-9.8163, 1.628, (1.805, 25.5)),
    (179.7489, 0.005, (1.55, 43.9)),
    (179.7489, 2.164, (1.772, 49.6)),
    (-9.8497, -1.027, None),
    (0.0, 1.077, None),
    (20.888, 2.926, (1.697, 55.5)),
    (-15.8651, 0.937, None),
    (39.544, 4.8, (1.544, 55.9)),
    (-5.5645, 0.03, (1.485, 53.2)),
    (-5.5645, 0.94, (1.656, 21.3)),
    (-57.8092, 2.068, None),
    (9.18, 1.8, (1.656, 21.3)),
    (12.0974, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 3.053, None),
]

ASPHERES = {  # K, A4 to A16
    4: (-95, -1.074e-03, 2.328e-04, -8.653e-05, 1.599e-05, -1.612e-06, 8.008e-08, -1.462e-09),
    5: (0.391552, -1.07e-03, 3.485e-04, -1.117e-04, 1.824e-05, -1.58e-06, 6.485e-08, -8.511e-10),
    14: (46.3302, -4.089e-04, 5.087e-06, -7.997e-07, 2.843e-08, -5.217e-10, 0, 0),
    15: A15,
    16: A15,  # the table prints the same values for surfaces 15 and 16
    17: (86.7436, -1.09e-03, 9.176e-06, -2.347e-07, 3.962e-08, -1.63e-09, 2.07e-11, 0),
    18: (-15.8591, -7.932e-04, -1.028e-04, 2.065e-06, 6.343e-08, -1.065e-09, -3.222e-11, 2.317e-13),
    19: (-25.3838, -3.769e-04, -9.514e-05, 4.261e-06, -4.613e-08, -1.624e-09, 7.472e-11, -1.125e-12),
}


def focal_length(surfaces, stop):
    """Of the (surface number, row) pairs given, in air."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=6.25 / 1.64)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in surfaces:
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


ELEMENTS = {1: 1, 2: 4, 3: 7, 5: 9, 6: 12, 7: 14, 9: 16, 10: 18}  # element: front surface
out = {"f": focal_length(enumerate(ROWS, start=1), 6)}
for element, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [(front, ROWS[front - 1]), (front + 1, (radius, thickness, None))]
    out[f"f_element{element}"] = focal_length(pair, front)
print(json.dumps(out))
