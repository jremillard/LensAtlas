"""US8416512B2/example-1: camera lens, 11 elements, 24.68 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 24.68 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    4: (-0.3708, -1.555746e-06, -1.3939289e-08, 2.748501e-11, -6.5858662e-14, 0.0, 0.0),
    17: (0.0, 1.9281313e-05, 1.5786425e-08, -4.7525462e-12, -5.1366647e-14, -1.6907605e-16, 3.729434e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.552, 2.309, (1.834, 37.34)),  # 1
    (23.396, 8.028, None),
    (32.895, 1.5, (1.7725, 49.36)),
    (23, 20.0, None),
    (51.669, 4.591, (1.84666, 23.78)),  # 5
    (-677.204, 4.817, None),
    (250, 1.25, (1.497, 81.61)),
    (32.503, 4.396, None),
    (30.409, 8.367, (1.741, 52.6)),
    (-91.336, 0.15, None),  # 10
    (506.247, 5.0, (1.6968, 55.46)),
    (-37.12, 1.25, (1.71736, 29.5)),
    (50.451, 3.493, None),
    (0.0, 5.528, None),  # 14: stop
    (-22.37, 1.285, (1.72825, 28.32)),  # 15
    (51.961, 4.984, (1.7725, 49.36)),
    (-53.166, 2.039, None),
    (378.927, 6.15, (1.59319, 67.9)),
    (-32.179, 0.15, None),
    (-57.983, 3.904, (1.72916, 54.67)),  # 20
    (-30.636, 37.85, None),
]


def build():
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
