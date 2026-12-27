"""US9599791B2/example-4: miniature camera lens, 5 elements, 3.843 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.843 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.40487, 0.5, (1.54488, 54.87)),  # 1
    (10.64452, 0.042, None),
    (0.0, 0.155, None),  # 3: stop
    (-4.05967, 0.265, (1.63351, 23.63)),
    (-25.00949, 0.446, None),  # 5
    (-24.63832, 0.374, (1.54488, 54.87)),
    (-5.74843, 0.294, None),
    (-2.11713, 0.757, (1.54488, 54.87)),
    (-0.95977, 0.436, None),
    (-1.5307, 0.265, (1.535, 56.3)),  # 10
    (2.71738, 0.516, None),
    (0.0, 0.221, (1.51633, 64.14)),
    (0.0, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    1: (-4.75808, 2.4676693e-01, -5.7779345e-01, 2.3965663e+00, -4.8746537e+00, 4.556933e+00, -1.6294026e+00),
    2: (-4.799522, -2.3501158e-03, 1.6685314e-01, -1.28038e+00, 2.8342783e+00, -2.6778318e+00, 9.2847769e-01),
    4: (-17.577209, 4.6757849e-02, -3.9904248e-01, 2.0015108e+00, -4.4439699e+00, 5.0320797e+00, -2.2394281e+00),
    5: (48.358284, 8.0754528e-02, -1.1426275e-01, 1.1423935e+00, -2.9521539e+00, 3.655131e+00, -1.6668081e+00),
    6: (-2.2558562, 9.6517286e-02, -1.1374725e+00, 1.9318996e+00, -1.1635376e+00, -4.0223493e-01, 5.0215195e-01),
    7: (-6.1741624, 1.536716e-02, -6.6291823e-01, 9.9473283e-01, -7.3743815e-01, 2.4841946e-01, -2.1350083e-02),
    8: (2.3294331, 9.1614728e-02, -9.1730629e-01, 2.0405352e+00, -2.3699382e+00, 1.6349665e+00, -4.8336805e-01),
    9: (-2.9000003, -1.0889964e-01, -8.7164491e-02, 2.957076e-01, -3.5649351e-01, 2.8163009e-01, -9.2747862e-02),
    10: (-6.7559693, -3.1006858e-02, 1.0290361e-01, -2.3500704e-01, 1.6803121e-01, -4.8558591e-02, 5.4963344e-03),
    11: (-12.497464, -1.1899721e-01, 2.1097949e-01, -2.4828746e-01, 1.5330832e-01, -4.8572159e-02, 6.2074606e-03),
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
