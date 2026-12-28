"""US4280757A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius (0 is flat), thickness, index
    (-4.8303, 0.2073, 1.49782),  # 1
    (0.9838, 0.6243, 1.43389),
    (-0.9655, 0.2098, 1.6425),
    (-1.9644, 2.0602, None),
    (3.0137, 0.462, 1.497),  # 5
    (-6.3585, 0.0262, None),
    (1.7094, 0.6243, 1.43389),
    (-2.5147, 0.1748, 1.64769),
    (-3.7964, 0.0125, None),
    (0.7219, 0.6493, 1.43389),  # 10
    (-1.8749, 0.3121, 1.64769),
    (0.9636, 0.1324, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
