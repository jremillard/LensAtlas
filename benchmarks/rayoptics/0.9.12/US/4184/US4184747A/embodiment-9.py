"""US4184747A/embodiment-9: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2355, 0.1869, 1.6223),  # 1
    (5.1341, 0.746, 1.72),
    (-1.9156, 4.0225, None),
    (3.5288, 0.6913, 1.4925),
    (-2.1463, 0.2459, 1.80741),  # 5
    (-288.1485, 0.0349, None),
    (2.388, 0.8657, 1.4925),
    (-1.7989, 0.3109, 1.58406),
    (-12.4704, 0.0024, None),
    (1.3593, 0.4225, 1.4925),  # 10
    (6.6031, 0.0239, None),
    (0.9896, 0.9919, 1.8061),
    (0.542, 0.1608, None),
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
