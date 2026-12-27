"""US9335516B2/example-6: miniature camera lens, 5 elements, 3.843 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.843 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.23, None),  # 1: stop
    (1.36426, 0.647, (1.544, 55.9)),
    (18.14375, 0.08, None),
    (-28.85319, 0.21, (1.65, 21.4)),
    (3.77563, 0.406, None),  # 5
    (-21.51869, 0.238, (1.65, 21.4)),
    (-11.4509, 0.364, None),
    (-2.05464, 0.574, (1.544, 55.9)),
    (-1.03765, 0.297, None),
    (20.06432, 0.504, (1.53, 55.8)),  # 10
    (1.29036, 0.551, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.4006377, 2.2172628e-01, -1.2407953e-01, 1.3575886e-01, -8.3195209e-02, 3.9895256e-02, -9.8107378e-03),
    3: (0.0, -4.5816987e-02, 1.240061e-01, -1.459902e-01, 2.0454782e-01, -2.7379359e-01, 1.7253749e-01),
    4: (-9.9999989, -5.3462678e-02, 2.2277804e-01, -4.5071228e-02, -4.5274167e-01, 6.5193559e-01, -2.7293723e-01),
    5: (-1.65797776, 2.8145658e-02, 1.6560053e-01, -3.5004945e-02, -1.4745114e-01, 2.0998357e-01, 4.3756024e-02),
    6: (451.10611, -1.510837e-01, -1.0073188e-01, 1.9916719e-01, -1.4039032e-01, 5.6236977e-02, 0.0),
    7: (92.98822, -1.0706321e-01, -6.355715e-02, 9.3853112e-02, -2.0036792e-02, 1.9382039e-02, 0.0),
    8: (0.8534786, 7.8723363e-02, 1.5488795e-02, -1.7474253e-01, 2.1764941e-01, -1.1202135e-01, 2.2671933e-02),
    9: (-3.5739608, -2.4392438e-02, 5.451684e-02, -7.7444005e-02, 4.773704e-02, -1.2924309e-02, 1.0797829e-03),
    10: (0.0, -2.6646448e-02, -1.9148505e-02, 8.3518124e-03, -6.6539755e-04, -1.1204555e-04, 1.5702424e-05),
    11: (-7.9217794, -4.6782156e-02, 1.2516841e-02, -4.6597727e-03, 1.0382126e-03, -1.3650096e-04, 8.0180736e-06),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
