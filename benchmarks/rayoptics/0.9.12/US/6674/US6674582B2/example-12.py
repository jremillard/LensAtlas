"""US6674582B2/example-12: microscope zoom objective, 24 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d15, d21, d26, d32
    1: (1.0, 157.0424, 0.5, 12.98785, 0.23856, 31.06254),
    2: (1.0, 157.0424, 7.49119, 6.8839, 10.28993, 20.12393),
    3: (1.0, 157.0424, 16.44147, 0.7617, 4.10423, 23.48155),
}


def rows(d15, d21, d26, d32):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d32, None),
        (-18.8143, 2.3881, 1.76182),
        (-12.6106, 2.2122, 1.48749),
        (23.6932, 1.5207, None),
        (-37.2242, 1.5318, 1.72151),  # 10
        (-93.7002, 2.3054, 1.48749),
        (-19.8944, d26, None),
        (19.7906, 3.1855, 1.56907),
        (-67.3471, 0.1, None),
        (19.6972, 3.3707, 1.497),  # 15
        (-32.6428, 1.8024, 1.76182),
        (114.5855, d21, None),
        (32.7966, 2.5339, 1.80518),
        (-12.2275, 1.0965, 1.755),
        (16.2484, 1.1384, None),  # 20
        (-14.2521, 1.0, 1.755),
        (74.8722, 1.0, 1.80518),
        (21.8288, d15, None),
        (66.6761, 4.7951, 1.43875),
        (-9.011, 1.8, 1.834),  # 25
        (-17.6178, 0.12, None),
        (22.3737, 3.2432, 1.43875),
        (-70.5171, 0.1145, None),
        (14.2079, 3.7667, 1.497),
        (-75.9201, 1.8339, 1.804),  # 30
        (26.9214, 4.0315, 1.43875),
        (-57.6991, 0.0982, None),
        (7.6931, 3.5287, 1.56907),
        (21.8606, 0.1201, None),
        (6.0079, 4.1376, 1.48749),  # 35
        (-13.6112, 1.075, 1.834),
        (5.2082, 1.1908, None),
        (0.0, 0.17, 1.521),
        (0.0, 0.0, None),
    ]


def build(table, epd, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), epd, distance).m))
print(json.dumps(out))
