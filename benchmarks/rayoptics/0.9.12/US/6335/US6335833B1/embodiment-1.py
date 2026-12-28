"""US6335833B1/embodiment-1: microscope zoom lens, 14 elements, 63 to 828 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d5, d10, d15
    1: (3.1424, 1.3, 98.453, 2.45),
    2: (10.856, 26.037, 53.319, 22.846),
    3: (41.393, 38.369, 4.083, 59.751),
}


def rows(d5, d10, d15):
    """Radius (0 is flat), thickness, index."""
    return [
        (53.134, 2.78, 1.51633),  # 1
        (-82.82, 0.3, None),
        (111.588, 3.0, 1.51633),
        (-53.373, 1.9, 1.834),
        (290.084, d5, None),  # 5
        (-61.961, 1.8, 1.58913),
        (15.248, 3.54, 1.80518),
        (30.023, 3.698, None),
        (-95.274, 3.47, 1.6779),
        (51.382, d10, None),  # 10
        (247.551, 2.05, 1.7552),
        (48.601, 2.78, 1.51633),
        (-75.142, 0.25, None),
        (63.249, 1.9, 1.497),
        (-78.439, d15, None),  # 15
        (-93.353, 1.65, 1.60311),
        (36.086, 1.68, 1.7552),
        (73.754, 5.0, None),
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
