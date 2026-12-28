"""US4184747A/embodiment-8: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2292, 0.2144, 1.6223),  # 1
    (5.0874, 0.6848, 1.72),
    (-1.8949, 3.9211, None),
    (3.5089, 0.7117, 1.4925),
    (-2.1129, 0.224, 1.80741),  # 5
    (0.0, 0.0348, None),
    (2.4077, 0.9142, 1.4925),
    (-1.7424, 0.275, 1.58406),
    (-11.8263, 0.0238, None),
    (1.37, 0.3722, 1.4925),  # 10
    (7.838, 0.0238, None),
    (0.9964, 1.0112, 1.8061),
    (0.5413, 0.1604, None),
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
