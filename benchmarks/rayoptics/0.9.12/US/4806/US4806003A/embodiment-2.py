"""US4806003A/embodiment-2: camera lens, 10 elements, 100 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 100 / 1.45

ASPHERES = {  # surface: conic constant, A4, A6, A8
    17: (0.0, 2.9251e-07, 3.6733e-11, -4.6789e-15),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (239.866, 5.364, (1.6228, 56.98)),  # 1
    (81.017, 28.732, None),
    (-286.259, 5.634, (1.6172, 54)),
    (155.205, 9.859, None),
    (155.466, 18.31, (1.7885, 45.68)),  # 5
    (-380.593, 22.535, None),
    (177.527, 16.62, (1.7885, 45.68)),
    (-966.828, 0.563, None),
    (114.698, 28.169, (1.765, 46.25)),
    (-90.911, 5.635, (1.72342, 37.88)),  # 10
    (83.782, 11.68, None),
    (0.0, 22.123, None),  # 12: stop
    (-57.194, 5.634, (1.7552, 27.51)),
    (238.447, 18.31, (1.72, 50.31)),
    (-97.321, 0.563, None),  # 15
    (-246.649, 9.859, (1.72, 50.31)),
    (-159.563, 0.563, None),
    (1154.173, 19.155, (1.72, 50.31)),
    (-97.584, 104.9734, None),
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
print(json.dumps(out))
