"""US9329363B2/example-7: miniature camera lens, 5 elements, 3.909 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.909 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.114, None),  # 1: stop
    (2.00699, 0.782, (1.54488, 54.87)),
    (-3.06209, 0.102, None),
    (-7.23751, 0.305, (1.63351, 23.63)),
    (4.22966, 0.467, None),  # 5
    (-1.46757, 0.453, (1.54488, 54.87)),
    (-1.06226, 0.1, None),
    (-33.22561, 0.394, (1.63351, 23.63)),
    (-245.96706, 0.312, None),
    (5.05923, 0.55, (1.54488, 54.87)),  # 10
    (1.46783, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    2: (-9.8745876, -1.6503152e-02, 8.3395354e-01, -2.5971182e+00, 3.603265e+00, -2.5406219e+00, 6.3075225e-01),
    3: (6.5237733, -2.9250719e-02, 2.5141911e-01, -1.7553789e+00, 3.3714603e+00, -2.7533548e+00, 8.4634195e-01),
    4: (-21.000005, 8.6379225e-02, 8.2639383e-02, -1.4829539e+00, 2.6997139e+00, -1.7669708e+00, 4.3307841e-01),
    5: (-21.000007, 2.2490019e-01, -3.2380897e-01, 5.1927483e-01, -8.3394954e-01, 7.6550471e-01, -2.116372e-01),
    6: (-2.6186042, -3.5223195e-02, -1.6043872e-02, 4.7761051e-01, -6.4578307e-01, 4.2517736e-01, -1.3899374e-01),
    7: (-4.5511233, -2.7638525e-01, 2.9647131e-01, 8.3181862e-02, -4.0839633e-01, 5.3017376e-01, -2.2680033e-01),
    8: (-21.000007, 1.7229206e-01, -3.8839044e-01, 5.0323344e-01, -4.1459313e-01, 1.8608912e-01, -3.3776365e-02),
    9: (19.000009, 1.7331928e-04, -2.0932579e-01, 4.627526e-01, -4.2297352e-01, 1.7831139e-01, -2.8477497e-02),
    10: (3.6168016, -1.9460245e-01, -1.3858203e-01, 4.5770968e-01, -3.5494081e-01, 1.2233297e-01, -1.6315231e-02),
    11: (-5.9482841, -1.761658e-01, 1.6202473e-01, -6.7435584e-02, 1.4183206e-02, -1.4375223e-03, 4.4010808e-05),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
