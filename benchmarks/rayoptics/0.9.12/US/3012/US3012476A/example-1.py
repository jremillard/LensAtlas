"""US3012476A/example-1: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (93.062, 12.25, 1.79128),  # 1
    (418.915, 2.5, None),
    (42.327, 14.75, 1.64515),
    (150.094, 5.596, 1.69416),
    (30.002, 10.25, None),  # 5
    (0.0, 10.0, None),  # 6: stop
    (-38.777, 4.058, 1.67158),
    (81.631, 15.25, 1.74793),
    (-58.885, 0.5, None),
    (583.188, 6.75, 1.79128),  # 10
    (-176.5, 0.5, None),
    (300.246, 5.096, 1.79128),
    (-400.825, 54.4221, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
