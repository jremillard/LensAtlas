# Water immersion microscope objective, 25x, NA 1.05

- lens: US7869132B2/embodiment-5
- source: US7869132B2
- example: Embodiment 5, Table 13, in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.193
- numerical_aperture: 1.05
- wavelength_um: 0.5876
- reading: AI

## Description

A water immersion microscope objective by Olympus Corporation for laser scanning microscopes that
look deep into living tissue with infrared light, from the patent "Immersion microscope objective
and laser scanning microscope system using same". One lens group is moved to correct for the depth
in the tissue. This table is for a depth of 0.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: not given in the text.
- Image plane: the specimen at the printed depth of 0.3 mm, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.2713 | 3.8 | 1.673 / 38.15 | patent surface 21 |
| 2 | -74.109 | 7.2144 | air | patent surface 20 |
| 3 | 23.5 | 2.2003 | 1.61336 / 44.49 | patent surface 19 |
| 4 | 9.2205 | 4.0132 | air | patent surface 18 |
| 5 | -6.1297 | 2.1608 | 1.741 / 52.64 | patent surface 17 |
| 6 | 35.0452 | 10.2751 | 1.497 / 81.14 | patent surface 16 |
| 7 | -10.096 | 1.2027 | air | patent surface 15 |
| 8 | 26.2738 | 1.9033 | 1.72916 / 54.68 | patent surface 14 |
| 9 | 11.2095 | 9.8713 | 1.43875 / 94.97 | patent surface 13 |
| 10 | -13.6516 | 1.8974 | 1.61336 / 44.49 | patent surface 12 |
| 11 | -53.4526 | 0.5958 | air | patent surface 11 |
| 12 | 18.9286 | 5.3826 | 1.43875 / 94.93 | patent surface 10 |
| 13 | infinity | 2.1075 | 1.673 / 38.15 | patent surface 9 |
| 14 | 13.5584 | 7.9936 | 1.497 / 81.14 | patent surface 8 |
| 15 | -35.866 | 0.5476 | air | patent surface 7 |
| 16 | 17.8511 | 5 | 1.56907 / 71.3 | patent surface 6 |
| 17 | -75.6448 | 0.6255 | air | patent surface 5 |
| 18 | 7.0345 | 6.3714 | 1.7725 / 49.6 | patent surface 4 |
| 19 | 5.1557 | 0.92 | 1.45852 / 67.83 | patent surface 3 |
| 20 | infinity | 1.8048 | 1.33422 / 55.89 | patent surface 2 |
| 21 | infinity | 0.3 | 1.36 / 58 | water, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.134036 | mm | 0.03 | printed | head of Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** the printed `f` is 7.134036; the table gives 7.193. The printed ratios f/f2
  (0.16607) and f/f3 (0.010885) follow from the table with 7.193, and so does the magnification of
  25 with a tube lens of 180 mm. So the printed focal length is the doubtful number, not the table.
- The specimen is 0.3 mm deep, with index 1.36. At the d line the paraxial focus lies 0.41 mm deep:
  the objective is corrected for light of 700 to 1100 nm.
- Table 15 prints the spaces for other depths: working distance 2.05514 and spaces 0.46698 and
  1.33155 (surfaces 9 and 13 of the patent) for no tissue, 0.87742, 0.91827 and 0.88026 for 1.2 mm.
- With NA 1.05 the light on the axis meets within 2 waves at the d line, though the lens is made for
  infrared light.
- The table was read by an AI from the text of the patent and traced before it was taken.
