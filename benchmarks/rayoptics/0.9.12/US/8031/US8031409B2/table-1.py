"""US8031409B2/table-1: telephoto lens, 14 elements, 85 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 85 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.4986, 4.8, (1.772499, 49.6)),  # 1
    (-117.9415, 0.1, None),
    (44.3101, 3.0, (1.696797, 55.53)),
    (118.411, 1.3, None),
    (-190.2091, 1.3, (1.717362, 29.52)),  # 5
    (26.8256, 4.5, (1.699998, 48.08)),
    (558.6033, 2.49595, None),
    (179.5945, 1.3, (1.5168, 64.12)),
    (21.535, 3.2, None),
    (-39.8733, 1.3, (1.5168, 64.12)),  # 10
    (37.9197, 1.8, (1.84666, 23.78)),
    (122.172, 17.38925, None),
    (0.0, 16.18097, None),  # 13: stop
    (55.4457, 3.0, (1.5168, 64.12)),
    (-57.4772, 0.1, None),  # 15
    (42.8755, 1.3, (1.755199, 27.51)),
    (21.4944, 4.4, (1.49782, 82.56)),
    (-142.0701, 4.99729, None),
    (-133.7831, 1.3, (1.834, 37.16)),
    (20.9234, 2.8, (1.84666, 23.78)),  # 20
    (44.2606, 7.4995, None),
    (-23.2425, 1.5, (1.518229, 58.9)),
    (-31.2679, 0.1, None),
    (88.0814, 3.5, (1.785896, 44.2)),
    (-83.7255, 41.97225, None),  # 25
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
