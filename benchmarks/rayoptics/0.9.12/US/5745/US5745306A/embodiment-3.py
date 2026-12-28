"""US5745306A/embodiment-3: camera lens, 10 elements, 588 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 588 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.5168, 64.1)),  # 1
    (0.0, 1.2, None),
    (247.184, 18.3, (1.49782, 82.52)),
    (-702.03, 0.2, None),
    (217.555, 19.8, (1.49782, 82.52)),  # 5
    (-491.808, 2.5, None),
    (-463.433, 6.5, (1.804109, 46.54)),
    (388.465, 154.5, None),
    (104.65, 5.5, (1.804109, 46.54)),
    (68.001, 14.9, (1.49782, 82.52)),  # 10
    (7079, 33.4177, None),
    (524.96, 2.8, (1.787971, 47.47)),
    (93.816, 3.4, None),
    (-284.159, 5.7, (1.805182, 25.41)),
    (-64.019, 2.8, (1.64, 60.03)),  # 15
    (86.558, 16.5738, None),
    (112.205, 7.0, (1.518601, 69.98)),
    (-83.713, 3.5, (1.80384, 33.89)),
    (-160.774, 2.7, None),
    (0.0, 36.5, None),  # 20: stop
    (0.0, 2.0, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 115.6862, None),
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
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
