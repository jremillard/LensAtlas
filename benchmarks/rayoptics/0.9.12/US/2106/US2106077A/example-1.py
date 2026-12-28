"""US2106077A/example-1: camera lens, 7 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 486.1327  # nm
STOP = 7
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (61.02, 5.535, 1.62812),  # 1
    (159.9, 0.242, None),
    (38.82, 6.585, 1.6178),
    (162.1, 6.343, None),
    (159.9, 2.929, 1.59183),  # 5
    (24.9, 10.09, None),
    (0.0, 7.0, None),  # 7: stop
    (-28.56, 3.03, 1.59183),
    (0.0, 1.656, 1.63585),
    (61.02, 7.999, 1.63108),  # 10
    (-43.1, 2.444, None),
    (371.1, 6.343, 1.64548),
    (-61.02, 70.45, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
