"""US12271053B2/embodiment-7: wide-angle lens, 4 elements, 2.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.2 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.4819, 0.58, (1.787, 46.6)),  # 1
    (1.9868, 2.62, None),
    (3.036, 1.388, (1.787, 46.6)),
    (-6.9092, -0.038, None),
    (0.0, 0.796, None),  # 5: stop
    (-2.4598, 1.074, (1.656, 18.4)),
    (-2.1898, 0.05, None),
    (10.823, 0.6, (1.535, 56)),
    (24.2594, 2.0, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 0.479, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-3.05638, -4.56570428e-02, 3.22066478e-02, -5.67887654e-02, 6.43182893e-02, -3.44120941e-02, 7.14294012e-03),
    7: (-5.04947, -2.40658163e-02, 7.60385784e-03, -3.40526197e-03, 2.64156225e-03, -2.96319648e-04, -3.99248264e-05),
    8: (-10.3016, 1.67704309e-02, -1.28353215e-02, 3.02871736e-03, 4.29961528e-04, -1.80105307e-04, 1.43363133e-05),
    9: (63.2213, -1.46648873e-02, 6.59262729e-03, -3.39775642e-03, 1.0054222e-03, -8.38712319e-05, 1.31802517e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
