"""US7643216B2/library-a: microscope objective, f = 50, f/0.9. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTHS = (486.1327, 587.5618, 656.2725)
FIELDS = (0.0, 5.0, 8.0)
F_NUMBER = 0.9
STOP = 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 10.0, ()),
    (258.513, 8.8, (1.49845, 81.3)),
    (-79.7217, 6.0, (1.60718, 37.76)),
    (-193.866, 7.59559, ()),
    (-48.6973, 9.4, (1.58482, 40.56)),
    (-172.7772, 6.71704, ()),
    (-334.943, 22.7, (1.49845, 81.3)),
    (-65.5505, 0.2, ()),
    (86.5932, 21.2, (1.49845, 81.3)),
    (-96.5932, 9.0, (1.74794, 44.6)),
    (-487.025, 0.2, ()),
    (61.77, 10.0, (1.49845, 81.3)),
    (156.2255, 0.2, ()),
    (45.6448, 12.7, (1.49845, 81.3)),
    (143.2834, 33.26053, ()),
]


def build(epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=max(FIELDS), flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(w, 1.0) for w in WAVELENGTHS], ref_wl=1)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


focal = build(1.0)["analysis_results"]["parax_data"].fod.efl
fod = build(focal / F_NUMBER)["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "wd": fod.bfl}))
