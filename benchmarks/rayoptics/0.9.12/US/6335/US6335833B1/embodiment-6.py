"""US6335833B1/embodiment-6: microscope zoom lens, 14 elements, 63 to 828 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1427, 1.449, 98.526, 2.455),
    2: (10.774, 25.994, 53.696, 22.739),
    3: (41.413, 38.389, 4.122, 59.917),
}


def rows(d5, d10, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (55.775, 2.77, 1.497),  # 1
        (-113.831, 0.3, None),
        (151.399, 3.0, 1.56883),
        (-57.905, 1.87, 1.801),
        (784.659, d5, None),  # 5
        (-70.517, 1.78, 1.6393),
        (14.179, 3.6, 1.80518),
        (46.389, 4.4411, None),
        (-83.725, 2.26, 1.6779),
        (34.852, d10, None),  # 10
        (495.28, 1.94, 1.72342),
        (27.061, 2.66, 1.56883),
        (-130.922, 0.25, None),
        (48.114, 2.0, 1.48749),
        (-54.903, d15, None),  # 15
        (-97.008, 1.7, 1.70154),
        (31.924, 2.0, 1.7847),
        (101.307, 5.0, None),
        (40.647, 3.0, 1.52249),
        (190.448, 2.097, None),  # 20
        (35.524, 3.5, 1.48749),
        (0.0, 2.0, 1.57099),
        (26.819, 27.0, None),
        (0.0, 100.0, 1.51633),
        (0.0, 28.5, None),  # 25
        (0.0, 65.0, 1.56883),
        (0.0, 19.6031, None),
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
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
