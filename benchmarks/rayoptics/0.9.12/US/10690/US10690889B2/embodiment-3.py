"""US10690889B2/embodiment-3: miniature camera lens, 5 elements, 6.209 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.209 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2, None),  # 1: stop
    (-11.75232151, 1.487, (1.5441, 56.0637)),
    (-2.222219893, 0.159, None),
    (-2.177554354, 0.999, (1.66099, 20.3809)),
    (-2.442066392, 0.1, None),  # 5
    (3.667844409, 0.839, (1.5441, 56.0637)),
    (4.607507323, 0.256, None),
    (-26.21785173, 0.73, (1.66099, 20.3809)),
    (2.236975005, 0.669, None),
    (2.403368712, 1.5, (1.5441, 56.0637)),  # 10
    (20.94196511, 0.228, None),
    (0.0, 0.15, (1.517, 64.13)),
    (0.0, 2.887, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-79.39146, -1.465223e-02, 2.263234e-03, -7.233651e-04, 9.76714e-05),
    3: (0.0, 1.768331e-02, 9.173021e-03, -3.365912e-03, 5.085598e-04),
    4: (0.0, 1.531512e-02, 1.455119e-02, -4.592298e-03, 6.531089e-04),
    5: (0.0, 1.175377e-02, 7.498516e-03, -1.828378e-03, 2.083852e-04),
    6: (0.0, -8.179961e-03, 2.865687e-03, -3.658498e-04, -3.481358e-05),
    7: (0.0, 3.518529e-02, -2.923388e-02, 5.97419e-03, -4.490713e-04),
    8: (0.0, 6.214536e-02, -2.879569e-02, 5.962952e-03, -4.243846e-04),
    9: (0.0, -4.512325e-02, 7.944868e-03, -5.817546e-04, 5.10588e-05),
    10: (-1.301536, -2.374358e-02, 4.48874e-03, -9.384138e-04, 6.184391e-05),
    11: (87.32091, 7.838751e-03, -2.160798e-03, 1.255253e-04, -3.268125e-05),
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
