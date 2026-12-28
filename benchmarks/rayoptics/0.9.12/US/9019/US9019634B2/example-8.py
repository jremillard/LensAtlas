"""US9019634B2/example-8: camera lens, 6 elements, 0.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.93 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.9353, 1.0001, (1.7725, 49.6)),  # 1
    (3.3026, 2.33152, None),
    (-9.2276, 1.00002, (1.5339, 55.9)),
    (1.8067, 1.19161, None),
    (-14.7807, 1.70001, (1.6336, 23.6)),  # 5
    (-4.2006, 0.61714, None),
    (0.0, 0.20001, None),  # 7: stop
    (3.2299, 1.5002, (1.755, 52.3)),
    (-3.0919, 0.40417, None),
    (-2.3268, 0.60198, (1.9229, 18.9)),  # 10
    (8.1157, 0.10004, None),
    (2.9136, 1.50009, (1.5339, 55.9)),
    (-1.6243, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.09866, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.165001e-02, 9.5757739e-03, 1.0451234e-03, -2.8985068e-03, -9.2399451e-06, 1.4244246e-04),
    4: (-1.0, 7.9228128e-03, 1.9838866e-02, 1.7711872e-02, 8.628876e-03, -2.2026234e-03, -5.8572144e-03),
    5: (-1.0, 7.5105232e-03, -9.3254512e-03, -1.9101014e-05, 3.4820491e-03, 1.6050183e-03, -2.3049936e-03),
    6: (-1.0, -2.6184159e-03, 3.2705289e-03, -4.4794584e-04, 7.0603398e-05, 4.1220718e-04, 4.7444046e-04),
    12: (-1.0, -2.6813985e-02, -5.7551683e-03, 5.9193536e-03, 3.1091072e-03, 5.1868097e-04, 1.4364395e-04),
    13: (-1.0, -1.5195553e-03, 3.0531743e-02, 1.3435523e-03, -3.2356532e-03, 1.6948655e-04, 3.5038515e-03),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
