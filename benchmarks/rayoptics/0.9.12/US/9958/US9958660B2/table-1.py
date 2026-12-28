"""US9958660B2/table-1: microscope relay lens, 14 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d12, d17, d19
    1: (1.0, 75.381, 3.415, 10.173, 36.44),
    2: (1.0, 83.068, 14.801, 8.351, 19.189),
    3: (1.0, 66.348, 42.985, 1.337, 14.739),
}


def rows(d12, d17, d19):
    """Radius (0 is flat), thickness, index."""
    return [
        (138.615, 3.0, 1.755),  # 1
        (36.813, 9.0, 1.497),
        (-39.276, 1.0, None),
        (42.085, 7.0, 1.497),
        (-146.561, 3.0, 1.8081),  # 5
        (227.079, d19, None),
        (20.465, 3.5, 1.59522),
        (59.914, d17, None),
        (92.068, 4.0, 1.8),
        (-16.442, 1.5, 1.43875),  # 10
        (19.569, 2.027, None),
        (-12.838, 1.0, 1.74951),
        (22.204, d12, None),
        (56.514, 2.0, 1.8),
        (18.473, 4.5, 1.497),  # 15
        (-34.5, 0.4, None),
        (25.864, 3.5, 1.59522),
        (-63.954, 32.131, None),
        (0.0, 25.0, None),
        (-25.036, 2.7, 1.7725),  # 20
        (-179.693, 6.0, 1.497),
        (-29.929, 1.0, None),
        (-155.399, 4.0, 1.48749),
        (-34.16, -55.239, None),
        (0.0, -0.0167, None),  # 25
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
