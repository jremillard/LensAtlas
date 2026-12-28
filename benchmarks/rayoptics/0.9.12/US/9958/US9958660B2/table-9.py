"""US9958660B2/table-9: microscope relay lens, 13 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d10, d15, d18
    1: (1.0, 70.114, 16.659, 46.728, 1.228),
    2: (1.0, 70.114, 34.385, 16.115, 14.115),
    3: (1.0, 70.114, 37.752, 2.085, 24.777),
}


def rows(d10, d15, d18):
    """Radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.3, 1.7552),  # 1
        (139.516, 5.7, 1.48749),
        (-54.286, 0.5, None),
        (0.0, 3.5, 1.48749),
        (-134.08, d18, None),  # 5
        (94.281, 5.6, 1.618),
        (-69.577, 4.0, 1.80518),
        (-150.935, d15, None),
        (16.28, 4.6, 1.7495),
        (-27.718, 2.7, 1.53172),  # 10
        (15.482, 3.362, None),
        (-19.11, 2.0, 1.7552),
        (19.11, d10, None),
        (78.37, 2.4, 1.7552),
        (29.857, 5.3, 1.48749),  # 15
        (-36.574, 0.579, None),
        (34.901, 3.4, 1.713),
        (149.6, 53.64, None),
        (0.0, 30.354, None),
        (-73.84, 4.0, 1.7552),  # 20
        (99.22, 5.9, 1.60311),
        (-34.779, -52.832, None),
        (0.0, -0.00244, None),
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
