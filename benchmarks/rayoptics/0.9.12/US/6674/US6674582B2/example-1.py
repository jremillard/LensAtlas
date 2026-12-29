"""US6674582B2/example-1: microscope zoom objective, 20 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d18, d24, d29
    1: (0.025, 157.0375, 1.50356, 12.6587, 84.32435),
    2: (0.02, 157.0375, 20.3202, 8.6095, 69.55691),
    3: (0.015, 157.0375, 29.72845, 0.5111, 68.24706),
}


def rows(d18, d24, d29):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d29, None),
        (29.2453, 3.7906, 1.48749),
        (-27.3412, 2.5, 1.7185),
        (-200.2317, 0.1, None),
        (44.9254, 2.4841, 1.48749),  # 10
        (-90.7258, d24, None),
        (84.0355, 2.1115, 1.80518),
        (-14.2484, 1.0203, 1.51823),
        (16.7672, 1.4452, None),
        (-13.0278, 1.5, 1.7552),  # 15
        (-24.5965, 2.2472, 1.741),
        (32.4034, d18, None),
        (0.0, 3.3779, None),
        (136.7298, 2.0367, 1.51823),
        (-50.6501, 0.1, None),  # 20
        (37.5765, 3.9815, 1.43875),
        (-9.1121, 3.3424, 1.804),
        (-51.9492, 0.1, None),
        (21.4783, 2.5665, 1.497),
        (-101.2916, 0.15, None),  # 25
        (14.6612, 5.7435, 1.497),
        (-13.3863, 2.2857, 1.788),
        (-46.2811, 0.1, None),
        (12.5242, 2.9416, 1.56907),
        (-42.787, 0.1, None),  # 30
        (8.7211, 4.789, 1.651),
        (-5.9444, 1.2783, 1.834),
        (6.7337, 1.2514, None),
        (0.0, 0.17, 1.521),
        (0.0, 0.0, None),  # 35
    ]


def build(table, na, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "NA"], value=na)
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
for position, (na, distance, *spaces) in POSITIONS.items():
    out[f"m_{position}"] = abs(float(build(rows(*spaces), na, distance).m))
print(json.dumps(out))
