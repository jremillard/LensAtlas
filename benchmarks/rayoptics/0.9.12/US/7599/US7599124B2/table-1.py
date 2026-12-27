"""US7599124B2/table-1: zoom lens, 18 elements, 71.5 to 194 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d16, d21
    1: (71.5, 2.88, 1.196, 32.139, 12.812),
    2: (117.4, 2.88, 23.894, 20.845, 1.408),
    3: (194.0, 2.88, 37.806, 2.041, 6.3),
}


def rows(d8, d16, d21):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (336.3205, 2.0, (1.7859, 43.9)),  # 1
        (78.4246, 10.582, (1.48749, 70.4)),
        (-1004.7183, 20.101, None),
        (87.2384, 2.0, (1.69895, 30.1)),
        (66.6285, 11.387, (1.48749, 70.4)),  # 5
        (-2110.656, 0.2, None),
        (114.6596, 7.805, (1.497, 81.6)),
        (-532.5578, d8, None),
        (-495.1986, 4.174, (1.84666, 23.8)),
        (-67.151, 1.2, (1.64, 60.2)),  # 10
        (88.0318, 2.754, None),
        (-233.3123, 1.2, (1.64, 60.2)),
        (51.9905, 3.044, (1.84666, 23.8)),
        (97.6171, 4.178, None),
        (-66.3984, 1.2, (1.7859, 43.9)),  # 15
        (178.6227, d16, None),
        (2391.1738, 3.258, (1.8061, 40.7)),
        (-100.7101, 0.2, None),
        (132.6524, 5.852, (1.497, 81.6)),
        (-61.1716, 1.2, (1.84666, 23.8)),  # 20
        (-160.2407, d21, None),
        (34.6669, 7.041, (1.497, 81.6)),
        (391.7479, 1.927, None),
        (0.0, 9.645, None),  # 24: stop
        (-162.8613, 1.2, (1.62004, 36.3)),  # 25
        (141.754, 22.815, None),
        (267.9086, 3.303, (1.834, 37.3)),
        (-99.3972, 9.536, None),
        (-27.1236, 1.2, (1.8061, 33.3)),
        (-77.3739, 0.433, None),  # 30
        (80.0747, 4.025, (1.62004, 36.3)),
        (-293.117, 46.696, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
