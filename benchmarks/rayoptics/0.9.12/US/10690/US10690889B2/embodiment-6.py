"""US10690889B2/embodiment-6: miniature camera lens, 5 elements, 3.983 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.983 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.732182293, 0.789, (1.5441, 56.0637)),
    (-4.738320848, 0.15, None),
    (-1.380778654, 0.356, (1.66099, 20.3809)),
    (-2.357318126, 0.166, None),  # 5
    (-29.85876999, 0.384, (1.5441, 56.0637)),
    (-5.304318431, 0.025, None),
    (2.961246799, 0.35, (1.5146, 56.5244)),
    (1.853263589, 0.887, None),
    (2.465260613, 0.406, (1.5441, 56.0637)),  # 10
    (1.44593775, 0.237, None),
    (0.0, 0.15, (1.517, 64.13)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-7.464898, 9.658021e-02, -1.606079e-02, -2.882121e-01, 4.237816e-01, -2.81157e-01),
    3: (-1.0, -1.265645e-01, -1.627994e-02, -6.311901e-02, 9.798892e-02, -5.075765e-02),
    4: (-1.0, 1.638825e-01, -2.005493e-02, -1.621029e-02, 1.215816e-01, -4.066664e-02),
    5: (-1.0, 4.207127e-01, -5.302771e-01, 4.436801e-01, -2.848798e-01, 1.04385e-01),
    6: (-1.0, 3.105134e-01, -5.839879e-01, 7.773193e-01, -7.927673e-01, 3.048218e-01),
    7: (-1.0, 1.831172e-01, -4.462185e-01, 8.2481e-01, -7.928616e-01, 2.925153e-01),
    8: (-1.0, 2.264502e-01, -7.327635e-01, 7.35592e-01, -4.106749e-01, 8.596226e-02),
    9: (-1.0, 1.167499e-02, -1.592351e-01, 1.019465e-01, -3.291471e-02, 4.311295e-03),
    10: (-4.31191, -3.804808e-01, 3.640379e-01, -2.246969e-01, 6.767839e-02, -7.461613e-03),
    11: (-6.400721, -1.533812e-01, 7.322779e-02, -2.603117e-02, 3.440842e-03, -2.493294e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
