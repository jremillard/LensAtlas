"""US6674582B2/example-3: microscope zoom objective, 21 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d19, d25, d30
    1: (0.025, 157.0375, 1.04004, 15.6774, 82.90536),
    2: (0.02, 157.0375, 22.99388, 10.6185, 66.01042),
    3: (0.015, 157.0375, 33.97095, 0.5006, 65.15125),
}


def rows(d19, d25, d30):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d30, None),
        (-351.2811, 2.0, 1.7185),
        (24.4619, 4.253, 1.48749),
        (-53.8545, 0.1, None),
        (24.309, 3.121, 1.6516),  # 10
        (190.2618, d25, None),
        (18.4418, 3.0602, 1.80518),
        (-18.9069, 1.4, 1.51633),
        (8.8235, 2.1489, None),
        (-9.6596, 2.3961, 1.741),  # 15
        (-5.5556, 1.5, 1.68893),
        (40.313, d19, None),
        (0.0, 1.5, None),
        (-49.5166, 1.6471, 1.48749),
        (-38.4458, 0.1, None),  # 20
        (34.0757, 3.9374, 1.497),
        (-8.1097, 1.499, 1.755),
        (-36.3563, 0.1, None),
        (17.8218, 3.4674, 1.497),
        (-16.3541, 1.5, 1.6445),  # 25
        (-77.8705, 0.191, None),
        (12.6055, 4.5515, 1.497),
        (-12.361, 3.9235, 1.8061),
        (-19.8866, 0.1, None),
        (7.6127, 2.7258, 1.755),  # 30
        (35.8191, 0.1, None),
        (15.8132, 2.6665, 1.48749),
        (-7.9051, 1.0066, 1.8061),
        (9.0363, 1.2122, None),
        (0.0, 0.17, 1.521),  # 35
        (0.0, 0.0, None),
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
