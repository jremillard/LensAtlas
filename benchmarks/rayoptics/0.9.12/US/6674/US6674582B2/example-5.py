"""US6674582B2/example-5: microscope zoom objective, 22 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # numerical aperture at the object, object distance, d18, d25, d31
    1: (0.025, 157.0375, 3.0614, 14.7575, 56.8364),
    2: (0.02, 157.0375, 6.83529, 7.8804, 59.93961),
    3: (0.0183333, 157.0375, 8.0932, 1.0034, 65.5587),
}


def rows(d18, d25, d31):
    """Radius (0 is flat), thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d31, None),
        (35.3886, 5.9392, 1.497),
        (-43.1902, 2.5213, 1.7185),
        (-83.1011, 0.96, None),
        (35.8407, 6.968, 1.51633),  # 10
        (-55.8408, 2.0, 1.59551),
        (73.3038, d25, None),
        (-25.9848, 2.0037, 1.834),
        (-11.3351, 1.7953, 1.5725),
        (13.2878, 1.2264, None),  # 15
        (-10.4294, 3.1734, 1.80518),
        (-8.6825, 1.4188, 1.6968),
        (12.715, 6.3045, 1.80518),
        (50.6542, d18, None),
        (0.0, 0.7, None),  # 20
        (331.8308, 2.7489, 1.56907),
        (-25.1987, 1.9346, None),
        (48.793, 6.9642, 1.43875),
        (-11.2851, 1.5, 1.834),
        (-29.8741, 0.1, None),  # 25
        (18.8068, 6.5164, 1.497),
        (-492.756, 0.2931, None),
        (15.8587, 5.7034, 1.43875),
        (-16.2558, 1.5205, 1.8061),
        (-150.294, 0.5615, None),  # 30
        (13.6112, 3.6239, 1.755),
        (-75.6687, 0.2273, None),
        (9.6255, 4.2101, 1.48749),
        (-10.3506, 3.3657, 1.8061),
        (9.5638, 0.8945, None),  # 35
        (0.0, 0.17, 1.521),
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
