"""Camera module lens, 3 elements, 4.613 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (1.260039, 0.05567776, -0.004946849, 0.0002815582),
    3: (-6.682073, 0.0463025, 0.0, 0.0),
    5: (-4.523719, 0.0, 0.0, 0.0),
    6: (-3.153085, 0.0, 0.0, 0.0),
    7: (-6.580016, -0.02089169, 0.01778772, -0.003035464),
    8: (-0.429804, 0.000749139, -0.0009743472, 0.001367406),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, None),  # 1
    (-3.035, 1.58, 1.52),
    (-2.407, 0.05, None),
    (0.0, 0.64, None),
    (3.063, 0.81, 1.59),  # 5
    (0.974, 0.24, None),
    (1.963, 1.53, 1.52),
    (-2.378, 4.8391, None),  # 8
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[4:6], first=5))
out["f_element3"] = focal_length(build(ROWS[6:8], first=7))
print(json.dumps(out))
