"""US8780466B2/embodiment-3: miniature camera lens, 5 elements, 2.27 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.27 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.119, None),  # 1: stop
    (1.312, 0.347, (1.544, 55.9)),
    (1.987, 0.149, None),
    (1.344, 0.22, (1.65, 21.4)),
    (1.036, 0.113, None),  # 5
    (2.406, 0.558, (1.544, 55.9)),
    (-1.341, 0.256, None),
    (-0.422, 0.25, (1.65, 21.4)),
    (-0.679, 0.035, None),
    (0.897, 0.622, (1.535, 56.3)),  # 10
    (0.979, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.59685, -3.502e-02, 3.2699e-01, -1.8024e+00, 4.2452e+00, -5.113e+00, 8.5519e-02, 0.0),
    3: (-26.575, -1.2829e-01, -2.2267e-01, -2.8161e-01, -1.0349e+00, 3.3679e-01, -1.2268e-01, 0.0),
    4: (-10.065, -6.6255e-01, -2.0085e-01, 1.1688e+00, -6.0381e+00, 5.4587e+00, 7.8495e-02, 0.0),
    5: (-5.2251, -6.5151e-01, 3.1007e-01, -6.3567e-01, -5.3805e-01, 1.0391e+00, -5.2648e-02, 0.0),
    6: (-30.0, -1.3572e-01, -4.684e-01, -2.758e-01, 7.5199e-01, -1.6673e+00, 2.7147e+00, -1.818e+00),
    7: (0.0051869, -1.8615e-01, -5.9111e-03, -7.2257e-01, 4.6829e-01, 2.4506e+00, -2.6152e+00, 0.0),
    8: (-2.6042, -3.6192e-01, -5.6489e-01, 1.3368e+00, -1.5508e+00, 1.0714e+00, 2.2683e+00, -2.7472e+00),
    9: (-0.77889, 5.0633e-01, -5.7362e-01, 2.9015e-01, 3.2078e-01, -2.0292e-01, -2.7269e-01, 3.4281e-01),
    10: (-7.8716, -2.3041e-01, 2.6385e-02, -6.7356e-02, 2.791e-02, 1.6369e-02, 2.1168e-02, -1.362e-02),
    11: (-5.2251, -1.1015e-01, 1.9859e-02, -1.645e-02, 1.1938e-02, -5.4095e-03, 1.1409e-03, 0.0),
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
