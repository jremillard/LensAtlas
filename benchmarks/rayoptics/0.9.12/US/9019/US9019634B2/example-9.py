"""US9019634B2/example-9: camera lens, 6 elements, 0.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.3662, 1.0001, (1.7725, 49.6)),  # 1
    (3.6065, 2.32029, None),
    (-9.5917, 1.00002, (1.5339, 55.9)),
    (1.7873, 1.27677, None),
    (-15.1422, 1.70001, (1.6336, 23.6)),  # 5
    (-4.2122, 0.5902, None),
    (0.0, 0.20001, None),  # 7: stop
    (3.2246, 1.5002, (1.755, 52.3)),
    (-3.0905, 0.40417, None),
    (-2.3252, 0.60198, (1.9229, 18.9)),  # 10
    (7.7324, 0.10004, None),
    (2.9669, 1.50009, (1.5339, 55.9)),
    (-1.623, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.09853, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.1903544e-02, 9.6727507e-03, 1.0674937e-03, -2.9158835e-03, -9.5875193e-06, 1.4246576e-04),
    4: (-1.0, 9.525082e-03, 2.080613e-02, 1.8030587e-02, 8.6806552e-03, -2.2082019e-03, -5.8533254e-03),
    5: (-1.0, 7.5782111e-03, -8.8911589e-03, 2.226278e-04, 3.5323132e-03, 1.5412693e-03, -2.4255053e-03),
    6: (-1.0, -1.9393557e-03, 3.4367199e-03, -4.6228391e-04, 8.6633691e-06, 3.6251208e-04, 4.6002726e-04),
    12: (-1.0, -2.6854927e-02, -5.6169777e-03, 6.0156642e-03, 3.1427576e-03, 5.1579764e-04, 1.3158408e-04),
    13: (-1.0, -1.7193117e-03, 3.0532502e-02, 1.3430953e-03, -3.2534905e-03, 1.6226469e-04, 3.5194545e-03),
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
