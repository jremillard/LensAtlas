"""US4588264A/embodiment-2: microscope objective, 12 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (3.2816, 0.4336, 1.78934),  # 1
    (-4.4631, 0.336, 1.713),
    (1.576, 2.2086, None),
    (-1.3344, 0.3221, 1.61266),
    (5.3823, 2.676, 1.49782),  # 5
    (-2.4378, 0.0146, None),
    (11.5554, 0.2036, 1.74443),
    (4.2575, 1.6908, 1.43388),
    (-3.2435, 0.171, 1.7459),
    (-6.2046, 0.0086, None),  # 10
    (5.0967, 1.5581, 1.43388),
    (-3.9457, 0.2591, 1.7495),
    (-12.479, 0.0135, None),
    (6.9326, 0.6374, 1.49782),
    (-28.1836, 0.0144, None),  # 15
    (3.773, 0.6929, 1.49782),
    (20.3731, 0.0144, None),
    (1.9368, 0.7072, 1.52359),
    (3.5289, 1.84572, None),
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
