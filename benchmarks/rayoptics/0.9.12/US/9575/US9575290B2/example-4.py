"""US9575290B2/example-4: miniature camera lens, 5 elements, 3.867 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.867 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.2637, 0.56, (1.54488, 54.87)),
    (19.78764, 0.106, None),
    (-4.56732, 0.212, (1.63351, 23.63)),
    (6.40626, 0.243, None),  # 5
    (3.05787, 0.243, (1.63351, 23.63)),
    (3.7093, 0.546, None),
    (-5.48697, 0.436, (1.63351, 23.63)),
    (-5.97443, 0.23, None),
    (1.47934, 0.506, (1.54488, 54.87)),  # 10
    (1.09638, 0.523, None),
    (0.0, 0.257, (1.51633, 64.14)),
    (0.0, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-1.2712565, -6.5712405e-02, 4.1147953e-01, 2.695391e+00, -2.0905795e+01, 5.153779e+01, -2.3598725e+01, -1.3705806e+02, 2.8139442e+02, -1.404501e+02, -1.6797533e+02, 2.5343709e+02, -1.1403486e+02, 1.4498081e+01),
    3: (-12.124926, -1.0776609e-01, 3.405605e-01, -2.4923598e-01, -2.0455817e+00, 9.7376005e-01, 1.9497846e+01, -2.9913829e+01, -5.4651617e+01, 1.8912323e+02, -1.6982276e+02, -6.7292288e+00, 9.4008559e+01, -4.0646974e+01),
    4: (0.9815435, -1.0619626e-02, 2.4370486e+00, -2.70611e+01, 1.6449557e+02, -5.8643978e+02, 1.2587488e+03, -1.47987e+03, 4.8918174e+02, 8.2120979e+02, -6.0471511e+02, -6.9655601e+02, 1.0106888e+03, -3.5252364e+02),
    5: (1.8087181, -2.3724511e-01, -2.6438473e-01, 2.320621e+01, -1.4245677e+02, 4.1843693e+02, -6.9514144e+02, 7.748612e+02, -7.7145927e+02, 2.9497002e+02, 1.557879e+03, -3.4667828e+03, 2.8928667e+03, -8.8761579e+02),
    6: (-2.1198396, -4.4275814e-01, -2.7899891e-01, 1.1177943e+01, -6.5416319e+01, 1.5958207e+02, -9.9703493e+01, -2.7014899e+02, 4.3549792e+02, 1.531508e+02, -6.3994044e+02, 1.4801928e+02, 3.7140658e+02, -2.04152e+02),
    7: (3.1019758, -1.9934769e-01, -5.9245686e-01, 2.6903253e+00, -6.5415288e+00, 1.1271244e+01, -2.0898036e+01, 4.1733881e+01, -5.8217212e+01, 5.2087404e+01, -4.2026219e+01, 4.0144479e+01, -2.6761207e+01, 7.1727213e+00),
    8: (13.933468, 2.3083855e-01, -6.96251e-01, 3.524794e-01, 1.6912672e+00, -1.9257441e+00, -4.5879761e+00, 1.0660407e+01, -7.3227314e+00, 1.608423e+00, -1.3468514e+00, 1.9996304e+00, -7.7296425e-01, 3.3049621e-02),
    9: (0.190089, -2.3735195e-01, -1.9407196e-01, 2.1968802e+00, -4.4696302e+00, 5.843938e+00, -6.5103432e+00, 4.9331593e+00, -1.1297047e+00, -1.1331358e+00, 5.1122443e-01, 4.1560851e-01, -3.4948503e-01, 7.115686e-02),
    10: (-10.1043989, -3.9809011e-01, 1.5741518e-01, 9.5842313e-03, 5.0941456e-01, -7.7274809e-01, 3.5146805e-01, 3.1138661e-02, -5.9511656e-02, 8.4750621e-04, 8.4460498e-03, -1.9321305e-03, 8.5408342e-06, 2.1094992e-05),
    11: (-5.5679703, -1.9603167e-01, 1.3560706e-02, 1.3047592e-01, -2.4151296e-02, -4.6107806e-02, -7.8002277e-03, 2.8152663e-02, 2.2140018e-04, -1.201197e-02, 5.657684e-03, -8.7998122e-04, -7.8181874e-06, 9.5879084e-06),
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
