"""US6842298B1/table-2: catadioptric microscope objective, 16 elements, 9.3749 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 1
EPD = 0.46874

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.0, None),  # 1: stop
    (91.85042, 3.5, 1.560287),
    (-24.379754, 15.135303, None),
    (-12.478841, 2.0, 1.560287),
    (-16.341363, 0.5, None),  # 5
    (20.417844, 2.0, 1.560287),
    (-619.526297, 11.13089, None),
    (81.628617, 5.0, 1.560287),
    (46.38262, 10.124973, None),
    (135.620838, 5.0, 1.560287),  # 10
    (73.040816, 73.826866, None),
    (-125.932264, 5.0, 1.560287),
    (-164.108468, -5.0, "mirror"),
    (-125.932264, -73.826866, None),
    (73.040816, -5.0, 1.560287),  # 15
    (135.620838, -10.124973, None),
    (46.38262, -5.0, 1.560287),
    (81.628617, 5.0, "mirror"),
    (46.38262, 10.124973, None),
    (135.620838, 5.0, 1.560287),  # 20
    (73.040816, 73.826866, None),
    (-125.932264, 5.0, 1.560287),
    (-164.108468, 4.997981, None),
    (-7.217097, 7.368018, 1.560287),
    (-8.200826, 4.888611, None),  # 25
    (-5.753897, 2.495664, 1.560287),
    (-7.26511, 0.49962, None),
    (-116.880084, 2.0, 1.560287),
    (-41.098609, 0.537963, None),
    (21.822865, 9.566301, 1.560287),  # 30
    (19.261704, 59.973849, None),
    (674.092453, 4.5, 1.560287),
    (-107.489747, 0.5, None),
    (27.666171, 2.998671, 1.560287),
    (25.945185, 6.495392, None),  # 35
    (74.468846, 5.52337, 1.560287),
    (-174.813731, 0.5, None),
    (39.024119, 5.297476, 1.560287),
    (119.056539, 0.5, None),
    (22.33152, 5.527379, 1.560287),  # 40
    (37.203165, 0.5, None),
    (12.178229, 6.998013, 1.560287),
    (20.810308, 10.113383, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
