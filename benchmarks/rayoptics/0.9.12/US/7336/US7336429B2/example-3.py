"""US7336429B2/example-3: camera lens, 16 elements, 56.1 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 56.1 / 4.4

ROWS = [  # radius (0 is flat), thickness, index
    (75.9323, 2.0, 1.84666),  # 1
    (52.161, 5.6701, 1.49782),
    (-1044.7209, 10.3, None),
    (66.1595, 5.1272, 1.48749),
    (-753.2747, 2.0, None),  # 5
    (1816.6242, 3.2694, 1.84666),
    (-22.9286, 1.2, 1.772499),
    (31.7893, 3.1628, None),
    (-23.288, 1.2, 1.772499),
    (-206.7476, 18.93291, None),  # 10
    (0.0, 1.4, None),  # 11: stop
    (-587.4114, 3.2398, 1.595509),
    (-55.1914, 0.2, None),
    (51.7471, 5.1836, 1.49782),
    (-23.3978, 1.2, 1.84666),  # 15
    (-45.6612, 0.2, None),
    (21.2218, 3.2429, 1.595509),
    (46.1602, 4.2112, None),
    (132.9859, 1.1, 1.84666),
    (38.8287, 3.324, 1.48749),  # 20
    (-63.9525, 3.0, None),
    (144.7819, 2.7288, 1.805181),
    (-30.6709, 1.1, 1.804398),
    (29.8104, 7.6837, None),
    (35.9832, 2.8689, 1.595509),  # 25
    (-138.6427, 2.4904, None),
    (-16.0977, 1.1, 1.772499),
    (-28.2521, 42.852363, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
