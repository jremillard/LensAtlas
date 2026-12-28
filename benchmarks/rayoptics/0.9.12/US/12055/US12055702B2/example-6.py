"""US12055702B2/example-6: wide-angle lens, 7 elements, 1 mm, f/5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10.1
STOP = 6
EPD = 1 / 5.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.4293, (2.0509, 26.94)),  # 1
    (0.8651, 0.3462, None),
    (-63.6381, 0.4847, (2.00001, 27.35)),
    (3.1984, 1.0108, (2, 20.69)),
    (-1.7738, 0.277, None),  # 5
    (0.0, 0.0485, None),  # 6: stop
    (-13.847, 0.4154, (1.83613, 33.79)),
    (1.6626, 0.9831, (1.57676, 68.19)),
    (-1.6291, 0.1385, None),
    (12.6805, 0.3462, (2.02973, 25.03)),  # 10
    (1.7169, 0.8446, (1.71702, 55.65)),
    (-2.2287, 0.4402, None),
    (0.0, 3.0118, (1.5592, 53.92)),
]


def build(distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = build(distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl / 1.5592}
# From surface 12, with the plates and the glass before the image as thickness / index.
out["bf"] = first_order(build()).bfl / 1.5592 + sum(thickness for _, thickness, _ in ROWS[11:-1])
print(json.dumps(out))
