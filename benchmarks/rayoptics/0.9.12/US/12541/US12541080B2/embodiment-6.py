"""US12541080B2/embodiment-6: camera lens, 4 elements, 15.22 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 15.22 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.1621, 2.2, (1.545, 56.1)),  # 1
    (-22.7067, 0.261, None),
    (0.0, 0.383, None),  # 3: stop
    (-3.0055, 1.036, (1.653, 21)),
    (18.2063, 0.267, None),  # 5
    (3.2907, 0.678, (1.71, 15.5)),
    (4.7509, 0.347, None),
    (4.1986, 0.976, (1.614, 26)),
    (6.4267, 6.411, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 2.498, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.114459, 3.9388455e-05, -1.0110606e-05, 2.1577412e-06, -2.9621385e-06, 4.1139536e-07, -3.2829582e-08, 0.0),
    2: (0.0, 8.6229294e-03, -1.2055211e-03, 1.0446734e-04, -1.523343e-05, 3.712157e-06, -7.5169373e-07, 5.1227824e-08),
    4: (-10.2142, 1.2008931e-02, -2.9241103e-03, 4.4949492e-04, -2.2819498e-05, -3.4951239e-06, 2.4354269e-07, 1.6591626e-08),
    5: (-97.9783, 7.9340615e-03, -2.5717772e-03, -3.0911392e-05, 1.7825347e-04, -4.9460866e-05, 5.618485e-06, -2.4057788e-07),
    6: (-8.26516, -1.7129533e-02, 7.0909635e-03, -1.9917861e-03, 3.0999295e-04, -2.0306211e-05, 2.157279e-06, -2.9628949e-07),
    7: (-17.9269, -3.4422236e-02, 1.6403402e-02, -4.5839967e-03, 6.0946039e-04, 1.5850244e-05, -1.1889528e-05, 1.135514e-06),
    8: (-0.391306, -5.2014542e-02, 1.0774926e-02, -1.8645883e-03, -3.7294053e-04, 2.1446729e-04, -3.2764731e-05, 1.6771406e-06),
    9: (-2.09956, -1.7052587e-02, 3.7278449e-04, 2.643552e-04, -1.9731261e-04, 6.2029657e-05, -8.9999299e-06, 4.8171017e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
